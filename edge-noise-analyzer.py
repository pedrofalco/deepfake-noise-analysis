import cv2
import numpy as np
from pathlib import Path
import argparse
import os

# HOW TO RUN:
# python edge_noise_analyzer.py --input input_folder --output output_folder --edge-threshold1 50 --edge-threshold2 150 --edge-width 3 --noise-threshold 0.5

class EdgeNoiseAnalyzer:
    def __init__(self, 
                 edge_threshold1=50,      
                 edge_threshold2=150,     
                 edge_width=3,           
                 noise_threshold=0.5):    # Lowered noise threshold
        self.edge_threshold1 = edge_threshold1
        self.edge_threshold2 = edge_threshold2
        self.edge_width = edge_width
        self.noise_threshold = noise_threshold

    def find_edges(self, gray):
        """Detect edges and create a dilated edge mask."""
        # Detect edges using Canny
        edges = cv2.Canny(gray, self.edge_threshold1, self.edge_threshold2)
        
        # Dilate edges to create region for analysis
        kernel = np.ones((self.edge_width, self.edge_width), np.uint8)
        edge_region = cv2.dilate(edges, kernel, iterations=1)
        
        return edges, edge_region

    def detect_noise(self, gray):
        """Detect noise by comparing with a blurred version."""
        blurred = cv2.GaussianBlur(gray, (3, 3), 0)
        noise = cv2.absdiff(gray, blurred)
        return noise

    def process_image(self, image_path):
        """Process a single image and highlight noise around edges."""
        # Read original image and convert to grayscale
        original = cv2.imread(str(image_path))
        if original is None:
            raise ValueError(f"Could not load image: {image_path}")

        # Convert to grayscale
        gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
        
        # Convert grayscale to BGR for colored highlighting
        result = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        
        # Find edges and edge regions
        edges, edge_region = self.find_edges(gray)
        
        # Detect noise
        noise = self.detect_noise(gray)
        
        # Create visualization
        # First, mark edges in red
        result[edges > 0] = [0, 0, 255]  # Red for edges
        
        # Then, mark noise in blue (only in edge regions, excluding the actual edges)
        noise_mask = (noise > self.noise_threshold) & (edge_region > 0) & (edges == 0)
        result[noise_mask] = [255, 0, 0]  # Blue for noise
        
        return result

def process_folder(input_folder, output_folder, **kwargs):
    # Convert to absolute paths
    input_folder = os.path.abspath(input_folder)
    output_folder = os.path.abspath(output_folder)
    
    print(f"Processing folder: {input_folder}")
    print(f"Output folder: {output_folder}")
    
    analyzer = EdgeNoiseAnalyzer(**kwargs)
    
    # Function to process a single image
    def process_single_image(img_file, relative_output_dir):
        try:
            print(f"\nProcessing: {img_file.name}")
            
            # Process image
            result = analyzer.process_image(img_file)
            
            # Create output directory if it doesn't exist
            output_dir = Path(output_folder) / relative_output_dir
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Save result
            output_file = output_dir / img_file.name
            cv2.imwrite(str(output_file), result)
            
        except Exception as e:
            print(f"Error processing {img_file.name}: {e}")

    # Function to recursively process directories
    def process_directory(current_dir, relative_path=""):
        # Get all image files in current directory
        png_files = list(current_dir.glob('*.png'))
        jpg_files = list(current_dir.glob('*.jpg')) + list(current_dir.glob('*.jpeg'))
        image_files = png_files + jpg_files
        
        # Process all images in current directory
        for img_file in image_files:
            process_single_image(img_file, relative_path)
        
        # Recursively process all subdirectories
        for subdir in current_dir.iterdir():
            if subdir.is_dir():
                new_relative_path = Path(relative_path) / subdir.name
                process_directory(subdir, new_relative_path)
    
    # Start processing from root directory
    process_directory(Path(input_folder))

def main():
    parser = argparse.ArgumentParser(description='Analyze noise around edges in images')
    parser.add_argument('--input', required=True, help='Input folder containing images')
    parser.add_argument('--output', default='edge_noise_results', help='Output folder for processed images')
    parser.add_argument('--edge-threshold1', type=int, default=50,
                        help='Lower threshold for edge detection (default: 50)')
    parser.add_argument('--edge-threshold2', type=int, default=150,
                        help='Upper threshold for edge detection (default: 150)')
    parser.add_argument('--edge-width', type=int, default=3,
                        help='Width of edge region to analyze (default: 3)')
    parser.add_argument('--noise-threshold', type=float, default=0.5,
                        help='Threshold for noise detection (default: 0.5)')
    
    args = parser.parse_args()
    
    process_folder(
        args.input,
        args.output,
        edge_threshold1=args.edge_threshold1,
        edge_threshold2=args.edge_threshold2,
        edge_width=args.edge_width,
        noise_threshold=args.noise_threshold
    )

if __name__ == "__main__":
    main()
