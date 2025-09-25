import os
import sys
import argparse
from pathlib import Path
from rembg import remove
from PIL import Image
import shutil
import torch
from carvekit.api.high import HiInterface

def parse_arguments():
    """
    Analisa os argumentos da linha de comando.

    Retorna:
        argparse.Namespace: Objeto contendo input_dir, output_dir e use_ai.
    """
    parser = argparse.ArgumentParser(description='Remove o fundo de imagens .webp.')
    parser.add_argument('-i', '--input_dir', type=str, required=True, help='Caminho para o diretório de entrada.')
    parser.add_argument('-o', '--output_dir', type=str, required=True, help='Caminho para o diretório de saída.')
    parser.add_argument('-ai', '--use_ai', action='store_true', help='Usar IA para remoção de fundo.')
    parser.add_argument('-ot', '--object_type', type=str, choices=['object', 'hairs-like'], help='Tipo de objeto para remoção de fundo. Requer o argumento --use_ai.')
    return parser.parse_args()

def create_directory(destination_path):
    """
    Cria o diretório de destino se não existir.

    Args:
        destination_path (Path): Caminho para o diretório de destino.
    """
    try:
        destination_path.mkdir(parents=True, exist_ok=True)
        print(f"Diretório criado: {destination_path}")
    except Exception as e:
        print(f"Erro ao criar o diretório {destination_path}: {e}")
        sys.exit(1)

def initialize_ai_interface(object_type="object"):
    """
    Inicializa a interface de IA para remoção de fundo.

    Args:
        object_type (str): Tipo de objeto para remoção de fundo. Pode ser "object" ou "hairs-like".

    Retorna:
        HiInterface: Instância da interface de IA.
    """
    try:
        cuda = torch.cuda.is_available()
        device = 'cuda' if cuda else 'cpu'
        print(f"Usando dispositivo: {device}")

        interface = HiInterface(
            object_type=object_type,
            batch_size_seg=5,
            batch_size_matting=1,
            device=device,
            seg_mask_size=640,  # Use 640 para Tracer B7 e 320 para U2Net
            matting_mask_size=2048,
            trimap_prob_threshold=231,
            trimap_dilation=30,
            trimap_erosion_iters=5,
            fp16=cuda
        )
        return interface
    except Exception as e:
        print(f"Erro ao inicializar a interface de IA: {e}")
        sys.exit(1)

def remove_background(image_path, destination_path, use_ai=False, ai_interface=None):
    """
    Remove o fundo da imagem e salva no diretório de destino.

    Args:
        image_path (Path): Caminho para a imagem de entrada.
        destination_path (Path): Caminho para salvar a imagem processada.
        use_ai (bool): Indica se deve usar IA para remoção de fundo.
        ai_interface (HiInterface, opcional): Instância da interface de IA.
    """
    try:
        if use_ai and ai_interface is not None:
            # Usa IA para remover o fundo
            images_without_background = ai_interface([str(image_path)])
            img_no_background = images_without_background[0]
            img_no_background.save(destination_path, 'WEBP')
        else:
            # Usa o método padrão (rembg)
            with Image.open(image_path) as img:
                img = img.convert("RGBA")
                img_no_background = remove(img)
                img_no_background.save(destination_path, 'WEBP')
    except Exception as e:
        print(f"Erro ao processar {image_path}: {e}")
        print("Verifique se a imagem está no formato correto e se o caminho está correto.")

def process_images(input_dir, output_dir, use_ai=False, ai_interface=None):
    """
    Processa todas as imagens .webp no diretório de entrada, removendo seus fundos.

    Args:
        input_dir (Path): Caminho para o diretório de entrada.
        output_dir (Path): Caminho para o diretório de saída.
        use_ai (bool): Indica se deve usar IA para remoção de fundo.
        ai_interface (HiInterface, opcional): Instância da interface de IA.
    """
    try:
        image_paths = [Path(root) / file for root, _, files in os.walk(input_dir) for file in files if file.lower().endswith('.webp')]
        image_count = len(image_paths)
        print(f"Encontradas {image_count} imagens.")
        print("Iniciando remoção de fundo...")

        # Mapeia todos os diretórios que precisam ser criados
        directories_to_create = set((image_path.relative_to(input_dir).parent for image_path in image_paths))
        for directory in directories_to_create:
            complete_destination = output_dir / directory
            create_directory(complete_destination)

        for current_index, image_path in enumerate(image_paths, start=1):
            relative_path = image_path.relative_to(input_dir)
            complete_destination = output_dir / relative_path

            # Remove o fundo e salva a imagem
            remove_background(image_path, complete_destination, use_ai, ai_interface)

            # Atualiza e exibe o índice de processamento atual
            print(f"\r[{current_index}/{image_count}] imagens processadas", end='')

        print()  # Move para a próxima linha após o processamento estar completo
    except Exception as e:
        print(f"Erro ao processar imagens: {e}")
        sys.exit(1)

def main():
    """
    Função principal que executa o processo de remoção de fundo.
    """
    args = parse_arguments()
    input_dir = Path(args.input_dir).resolve()
    output_dir = Path(args.output_dir).resolve()
    use_ai = args.use_ai
    object_type = args.object_type

    # Verifica se o diretório de entrada existe
    if not input_dir.is_dir():
        print(f"O diretório de entrada {input_dir} não existe.")
        sys.exit(1)

    # Cria o diretório de saída se não existir
    create_directory(output_dir)

    # Inicializa a interface de IA se necessário
    ai_interface = None
    if use_ai:
        ai_interface = initialize_ai_interface(object_type)

    # Processa as imagens
    process_images(input_dir, output_dir, use_ai, ai_interface)
    print("Processamento concluído com sucesso.")

if __name__ == '__main__':
    # Talvez seja necessário desativar o antivírus, por algum motivo algo de alguma lib está sendo mandando para a quarentena e bloqueando a execução
    main()