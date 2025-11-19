# Image to Hex Converter

A simple Python tool to convert images to hexadecimal color codes and vice versa.

## Features
- Convert any image to a list of hex color codes
- Reconstruct images from hex color codes
- Supports common image formats (PNG, JPEG, etc.)

## Requirements
- Python 3.6+
- Pillow library

## Installation
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Convert Image to Hex Codes
```bash
python main.py encode input.png output.txt
```
This will create a text file with:
- First line: image dimensions (width height)
- Second line: space-separated hex codes for each pixel

### Convert Hex Codes to Image
```bash
python main.py decode input.txt output.png
```
Input file format:
- First line: image dimensions (width height)
- Second line: hex codes (with or without spaces)

## Example
Input image (2x2 pixels):
```
Red    | Green
Blue   | White
```

Output hex file:
```
2 2
#FF0000#00FF00#0000FF#FFFFFF
```