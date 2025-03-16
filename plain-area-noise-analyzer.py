import cv2
import numpy as np
from pathlib import Path
import argparse
import os

# HOW TO RUN:
# python plain_area_noise_analyzer.py input_folder output_folder --block-size 64 --variance-threshold 500 --noise-threshold 1

class NoiseAnalyzer:
    def __init__(self, 
                 block_size=64,            # Size for plain area detection
                 variance_threshold=500,    # Threshold for plain area detection
                 noise_threshold=3):        # Lowered threshold for noise detection
        self.block_size = block_size
        self.variance_threshold = variance_threshold
        self.noise_threshold = noise_threshold

    def find_plain_areas(self, gray):
        """Identify areas with minimal detail/texture."""
        plain_mask = np.zeros_like(gray)
        
        for y in range(0, gray.shape[0], self.block_size):
            for x in range(0, gray.shape[1], self.block_size):
                # Extract block
                block = gray[y:y+self.block_size, x:x+self.block_size]
                
                if block.size > 0:
                    # Calculate local variance
                    block_variance = np.var(block)
                    
                    # If variance is low, mark as plain area
                    if block_variance < self.variance_threshold:
                        plain_mask[y:y+self.block_size, x:x+self.block_size] = 255
        
        return plain_mask

    def detect_noise(self, gray):
        """Detect noise by comparing with a blurred version."""
        # Use smaller kernel for more sensitive noise detection
        blurred = cv2.GaussianBlur(gray, (3, 3), 0)
        noise = cv2.absdiff(gray, blurred)
        return noise

    def process_image(self, image_path):
        """Process a single image and highlight both plain areas and noise."""
        # Read original image and convert to grayscale
        original = cv2.imread(str(image_path))
        if original is None:
            raise ValueError(f"Could not load image: {image_path}")

        # Convert to grayscale
        gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
        
        # Convert grayscale to BGR for colored highlighting
        result = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        
        # Find plain areas
        plain_mask = self.find_plain_areas(gray)
        
        # Detect noise
        noise = self.detect_noise(gray)
        
        # Create visualization
        # First, mark plain areas in red (slightly transparent)
        plain_overlay = result.copy()
        plain_overlay[plain_mask > 0] = [0, 0, 255]  # Red
        result = cv2.addWeighted(result, 0.7, plain_overlay, 0.3, 0)
        
        # Then, mark noise in blue (only in plain areas)
        noise_mask = (noise > self.noise_threshold) & (plain_mask > 0)
        result[noise_mask] = [255, 0, 0]  # Blue
        
        return result

def process_folder(input_folder, output_folder, **kwargs):
    # Convert to absolute paths
    input_folder = os.path.abspath(input_folder)
    output_folder = os.path.abspath(output_folder)
    
    print(f"Processing folder: {input_folder}")
    print(f"Output folder: {output_folder}")
    
    analyzer = NoiseAnalyzer(**kwargs)
    
    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)
    
    # Get list of all image files
    png_files = list(Path(input_folder).glob('*.png'))
    jpg_files = list(Path(input_folder).glob('*.jpg')) + list(Path(input_folder).glob('*.jpeg'))
    input_files = png_files + jpg_files
    
    print(f"Found {len(input_files)} image files")
    
    # Process each image
    for img_file in input_files:
        try:
            print(f"\nProcessing: {img_file.name}")
            
            # Process image
            result = analyzer.process_image(img_file)
            
            # Save result
            output_file = Path(output_folder) / img_file.name
            cv2.imwrite(str(output_file), result)
            
        except Exception as e:
            print(f"Error processing {img_file.name}: {e}")

def main():
    parser = argparse.ArgumentParser(description='Identify plain areas and noise in images')
    parser.add_argument('--input', required=True, help='Input folder containing images')
    parser.add_argument('--output', default='plain_area_noise_results', help='Output folder for processed images')
    parser.add_argument('--block-size', type=int, default=64,
                        help='Size of analysis blocks (default: 64)')
    parser.add_argument('--variance-threshold', type=float, default=500,
                        help='Threshold for plain area detection (default: 500)')
    parser.add_argument('--noise-threshold', type=float, default=1,
                        help='Threshold for noise detection (default: 1)')
    
    args = parser.parse_args()
    
    process_folder(
        args.input,
        args.output,
        block_size=args.block_size,
        variance_threshold=args.variance_threshold,
        noise_threshold=args.noise_threshold
    )

if __name__ == "__main__":
    main() 