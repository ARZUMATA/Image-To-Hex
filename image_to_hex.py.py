from PIL import Image
import sys
import os

def image_to_hex_list(image_path, output_path):
    # Open the image
    img = Image.open(image_path)
    
    # Convert to RGB if necessary (handles RGBA, P, etc.)
    img = img.convert('RGB')
    
    # Get image dimensions
    width, height = img.size
    
    # Generate hex codes
    hex_codes = []
    for y in range(height):
        for x in range(width):
            r, g, b = img.getpixel((x, y))
            hex_code = f"#{r:02X}{g:02X}{b:02X}"
            hex_codes.append(hex_code)
    
    # Write dimensions and hex codes to output file
    with open(output_path, 'w') as f:
        f.write(f"{width} {height}\n")
        f.write(''.join(hex_codes))

def hex_list_to_image(input_path, output_path):
    # Read hex codes from file
    with open(input_path, 'r') as f:
        lines = f.readlines()
    
    # First line contains dimensions
    width, height = map(int, lines[0].strip().split())
    
    # Second line contains hex codes
    hex_data = lines[1].replace('\n', '').replace(' ', '')  # Remove newlines and space

    # Split hex codes (every 7 characters)
    hex_codes = [hex_data[i:i+7] for i in range(0, len(hex_data), 7)]

    # Create new image
    img = Image.new('RGB', (width, height))
    
    # Fill image with pixel data
    pixels = []
    for hex_code in hex_codes:
        if hex_code:  # Skip empty strings
            r = int(hex_code[1:3], 16)
            g = int(hex_code[3:5], 16)
            b = int(hex_code[5:7], 16)
            pixels.append((r, g, b))
    
    img.putdata(pixels)
    img.save(output_path, 'PNG')

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python image_to_hex.py encode <input_image> <output_file>")
        print("  python image_to_hex.py decode <input_file> <output_image>")
        sys.exit(1)
        
    mode = sys.argv[1]
    
    if mode == "encode":
        if len(sys.argv) != 4:
            print("Usage: python image_to_hex.py encode <input_image> <output_file>")
            sys.exit(1)
        image_to_hex_list(sys.argv[2], sys.argv[3])
    elif mode == "decode":
        if len(sys.argv) != 4:
            print("Usage: python image_to_hex.py decode <input_file> <output_image>")
            sys.exit(1)
        hex_list_to_image(sys.argv[2], sys.argv[3])
    else:
        print("Invalid mode. Use 'encode' or 'decode'")
        sys.exit(1)