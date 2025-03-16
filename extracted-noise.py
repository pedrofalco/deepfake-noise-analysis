import cv2
import numpy as np
from pathlib import Path
import argparse
import os
import matplotlib.pyplot as plt

def load_image(image_path):
    """Load an image from the specified path."""
    try:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Failed to load image: {image_path}")
        return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Convert from BGR to RGB
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        return None

def extract_noise(img, blur_kernel_size=5, blur_sigma=0):
    """Extract noise from an image by subtracting a blurred version."""
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    
    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(gray, (blur_kernel_size, blur_kernel_size), blur_sigma)
    
    # Extract noise
    noise = cv2.absdiff(gray, blurred)
    
    return noise

def save_noise_visualization(noise, output_path):
    """Save the extracted noise visualization."""
    # Normalize noise for better visibility
    normalized_noise = cv2.normalize(noise, None, 0, 255, cv2.NORM_MINMAX)
    
    # Save the visualization
    cv2.imwrite(str(output_path), normalized_noise)

def process_image(image_path, output_path, blur_kernel_size=5, blur_sigma=0):
    """Process a single image and generate extracted noise visualization."""
    # Load image
    original = load_image(image_path)
    if original is None:
        return
    
    # Extract noise
    noise = extract_noise(original, blur_kernel_size, blur_sigma)
    
    # Save visualization
    save_noise_visualization(noise, output_path)

def process_directory(input_dir, output_dir, blur_kernel_size=5, blur_sigma=0):
    """Process all images in the input directory and its subdirectories."""
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    
    # Create output directory if it doesn't exist
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Process all files in current directory
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
    for file_path in input_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in image_extensions:
            # Create corresponding output path maintaining directory structure
            relative_path = file_path.relative_to(input_path)
            output_file = output_path / f"{relative_path.stem}_noise.png"
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            print(f"Processing: {file_path}")
            process_image(
                str(file_path),
                str(output_file),
                blur_kernel_size,
                blur_sigma
            )
        elif file_path.is_dir():
            # Recursively process subdirectories
            new_output_dir = output_path / file_path.name
            process_directory(
                str(file_path),
                str(new_output_dir),
                blur_kernel_size,
                blur_sigma
            )

def main():
    parser = argparse.ArgumentParser(description='Extract and Visualize Image Noise')
    parser.add_argument('--input', required=True, help='Input image path or directory')
    parser.add_argument('--output', default='extracted_noise_results', help='Output directory for results')
    parser.add_argument('--kernel-size', type=int, default=5, help='Gaussian blur kernel size (odd number)')
    parser.add_argument('--blur-sigma', type=float, default=0, help='Gaussian blur sigma value')
    
    args = parser.parse_args()
    
    # Ensure kernel size is odd
    if args.kernel_size % 2 == 0:
        args.kernel_size += 1
    
    # Process input
    if os.path.isfile(args.input):
        # Create output directory if needed
        os.makedirs(os.path.dirname(args.output), exist_ok=True)
        process_image(
            args.input,
            args.output,
            args.kernel_size,
            args.blur_sigma
        )
    elif os.path.isdir(args.input):
        process_directory(
            args.input,
            args.output,
            args.kernel_size,
            args.blur_sigma
        )
    else:
        print(f"Error: Input path {args.input} does not exist")

if __name__ == "__main__":
    main() 