# Image Background Removal Project

This project aims to remove the background of images in `.webp` format using traditional methods and artificial intelligence (AI). The application allows processing a directory of images, removing their backgrounds, and saving the results in a specified output directory.

## Features

- Background removal using traditional methods.
- Background removal using AI for more accurate results.
- Batch processing of images in a directory.
- Automatic creation of output directories.

## Requirements

- Python 3.9 to 3.11.7
- Python Libraries: `os`, `sys`, `argparse`, `pathlib`, `rembg`, `PIL`, `shutil`, `torch`, `carvekit`
- Carve-Kit: `https://github.com/OPHoperHPO/image-background-remove-tool`

## Installation

1. Clone the repository:
    ```sh
    git clone https://github.com/York-Lucis/background-remover.git
    cd background-remover
    ```

2. Create a virtual environment and activate it:
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3. Install the dependencies:
    ```sh
    pip install -r requirements.txt
    ```

### Configuration for CPU processing:
    ```sh
    pip install carvekit --extra-index-url https://download.pytorch.org/whl/cpu
    ```

### Configuration for GPU processing:
Make sure you have an NVIDIA GPU with 8 GB of VRAM.
Install CUDA Toolkit 12.1 and the video driver for your GPU.
    ```sh
    pip install carvekit --extra-index-url https://download.pytorch.org/whl/cu121
    ```

## Usage

### Command Line

To use the application via command line, run the `main.py` script with the necessary arguments:
    ```sh
    python main.py -i <input_dir> -o <output_dir> [--use_ai] [--object_type <object_type>]
    ```

### Examples

1. **Basic Usage:**
    Remove backgrounds from images in the input directory and save them to the output directory using traditional methods.
    ```sh
    python main.py -i ./input_images -o ./output_images
    ```

2. **Using AI for Background Removal:**
    Remove backgrounds using AI for more accurate results.
    ```sh
    python main.py -i ./input_images -o ./output_images --use_ai
    ```

3. **Specifying Object Type for AI:**
    Remove backgrounds using AI and specify the type of object for better results. The `object_type` can be either `object` or `hairs-like`.
    ```sh
    python main.py -i ./input_images -o ./output_images --use_ai --object_type object
    ```

4. **Using AI for Hair-like Objects:**
    Remove backgrounds using AI specifically for hair-like objects.
    ```sh
    python main.py -i ./input_images -o ./output_images --use_ai --object_type hairs-like
    ```
