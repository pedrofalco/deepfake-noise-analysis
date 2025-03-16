import os
import numpy as np
import matplotlib.pyplot as plt
import cv2
from scipy import fftpack
import argparse
from pathlib import Path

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

def is_low_light(img, threshold=50):
    """Determine if an image is taken in low-light conditions."""
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    mean_brightness = np.mean(gray)
    return mean_brightness < threshold

def extract_noise(img, blur_kernel_size=5, blur_sigma=0):
    """
    Extract noise from an image by subtracting a blurred version.
    """
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    
    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(gray, (blur_kernel_size, blur_kernel_size), blur_sigma)
    
    # Extract noise
    noise = cv2.absdiff(gray, blurred)
    
    return gray, noise

def create_noise_visualization(original_img, noise, amplification=3.0):
    """Create a visualization with noise highlighted in red."""
    # Create a copy of the original image
    visualization = original_img.copy()
    
    # Amplify noise for better visibility
    amplified_noise = cv2.multiply(noise, amplification)
    
    # Create a mask where noise is significant
    _, noise_mask = cv2.threshold(amplified_noise, 10, 255, cv2.THRESH_BINARY)
    
    # Apply red color to noise areas
    visualization[noise_mask > 0, 0] = 255  # Red channel
    visualization[noise_mask > 0, 1] = 0    # Green channel
    visualization[noise_mask > 0, 2] = 0    # Blue channel
    
    return visualization

def analyze_noise_statistics(noise):
    """Calculate statistical measures of the noise."""
    mean = np.mean(noise)
    std_dev = np.std(noise)
    min_val = np.min(noise)
    max_val = np.max(noise)
    
    # Calculate spread as percentage of possible range (0-255)
    noise_spread_percentage = ((max_val - min_val) / 255.0) * 100
    
    # Calculate percentages for different noise levels
    low_noise = (np.sum((noise > 5) & (noise <= 20)) / noise.size) * 100
    medium_noise = (np.sum((noise > 20) & (noise <= 50)) / noise.size) * 100
    high_noise = (np.sum(noise > 50) / noise.size) * 100
    
    return {
        'mean': mean,
        'std_dev': std_dev,
        'min': min_val,
        'max': max_val,
        'spread_percentage': noise_spread_percentage,
        'low_noise_pct': low_noise,
        'medium_noise_pct': medium_noise,
        'high_noise_pct': high_noise
    }

def perform_frequency_analysis(noise):
    """Perform Fourier Transform on the noise and return magnitude spectrum."""
    # Apply FFT
    f_transform = fftpack.fft2(noise)
    
    # Shift zero frequency component to center
    f_transform_shifted = fftpack.fftshift(f_transform)
    
    # Calculate magnitude spectrum (log scale for better visualization)
    magnitude_spectrum = 20 * np.log(np.abs(f_transform_shifted) + 1)
    
    return magnitude_spectrum

def visualize_results(original, gray, noise, noise_visualization, magnitude_spectrum, stats, output_path=None):
    """Display or save visualization of original image, noise, and frequency spectrum."""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    # Original RGB image
    axes[0, 0].imshow(original)
    axes[0, 0].set_title('Original Image')
    axes[0, 0].axis('off')
    
    # Grayscale image
    axes[0, 1].imshow(gray, cmap='gray')
    axes[0, 1].set_title('Grayscale Image')
    axes[0, 1].axis('off')
    
    # Extracted noise
    axes[0, 2].imshow(noise, cmap='gray')
    axes[0, 2].set_title('Extracted Noise')
    axes[0, 2].axis('off')
    
    # Noise visualization (red highlights)
    axes[1, 0].imshow(noise_visualization)
    axes[1, 0].set_title('Noise Visualization (Red)')
    axes[1, 0].axis('off')
    
    # Frequency spectrum
    axes[1, 1].imshow(magnitude_spectrum, cmap='viridis')
    axes[1, 1].set_title('Frequency Spectrum\n(Spatial Frequency Distribution)')
    axes[1, 1].set_xlabel('Low freq ← → High freq')
    axes[1, 1].set_ylabel('Low freq ← → High freq')
    
    # Noise histogram with fixed range
    axes[1, 2].hist(noise.ravel(), bins=256, range=(0, 255), density=True, color='gray', alpha=0.7)
    axes[1, 2].set_title('Noise Distribution Histogram')
    axes[1, 2].set_xlabel('Noise Intensity (0-255)')
    axes[1, 2].set_ylabel('% of Total Image Pixels')
    # Set fixed x-axis limits for consistency across all images
    axes[1, 2].set_xlim([0, 255])
    axes[1, 2].set_yscale('log')
    axes[1, 2].set_ylim([0.0001, 1.0])
    
    # Add percentage labels to y-axis
    axes[1, 2].yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: '{:.2%}'.format(y)))
    
    # Add statistics as text
    stats_text = (
        f"Noise Statistics:\n"
        f"Mean: {stats['mean']:.2f}\n"
        f"Std Dev: {stats['std_dev']:.2f}\n"
        f"Min: {stats['min']:.2f}\n"
        f"Max: {stats['max']:.2f}\n"
        f"Noise Spread: {stats['spread_percentage']:.1f}% of possible range\n"
        f"Pixel Noise Levels:\n"
        f"  Low (5-20): {stats['low_noise_pct']:.1f}%\n"
        f"  Medium (20-50): {stats['medium_noise_pct']:.1f}%\n"
        f"  High (>50): {stats['high_noise_pct']:.1f}%"
    )
    fig.text(0.02, 0.02, stats_text, fontsize=12, bbox=dict(facecolor='white', alpha=0.8))
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
    else:
        plt.show()

def process_image(image_path, output_path, blur_kernel_size=5, blur_sigma=0, noise_amplification=3.0):
    """
    Process a single image and generate noise visualization.
    Only outputs the noise visualization (red highlights).
    """
    # Load image
    original = load_image(image_path)
    if original is None:
        return
    
    # Extract noise
    gray, noise = extract_noise(original, blur_kernel_size, blur_sigma)
    
    # Create noise visualization
    noise_visualization = create_noise_visualization(original, noise, noise_amplification)
    
    # Save the visualization
    cv2.imwrite(str(output_path), cv2.cvtColor(noise_visualization, cv2.COLOR_RGB2BGR))

def process_directory(input_dir, output_dir, blur_kernel_size=5, blur_sigma=0, noise_amplification=3.0):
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
            output_file = output_path / relative_path
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            print(f"Processing: {file_path}")
            process_image(
                str(file_path),
                str(output_file),
                blur_kernel_size,
                blur_sigma,
                noise_amplification
            )
        elif file_path.is_dir():
            # Recursively process subdirectories
            new_output_dir = output_path / file_path.name
            process_directory(
                str(file_path),
                str(new_output_dir),
                blur_kernel_size,
                blur_sigma,
                noise_amplification
            )

def main():
    parser = argparse.ArgumentParser(description='Image Noise Analysis Tool')
    parser.add_argument('--input', required=True, help='Input image path or directory')
    parser.add_argument('--output', default='noise_analysis_results', help='Output directory for results')
    parser.add_argument('--kernel-size', type=int, default=5, help='Gaussian blur kernel size (odd number)')
    parser.add_argument('--blur-sigma', type=float, default=0, help='Gaussian blur sigma value')
    parser.add_argument('--amplification', type=float, default=3.0, help='Noise amplification factor for visualization')
    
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
            args.blur_sigma,
            args.amplification
        )
    elif os.path.isdir(args.input):
        process_directory(
            args.input,
            args.output,
            args.kernel_size,
            args.blur_sigma,
            args.amplification
        )
    else:
        print(f"Error: Input path {args.input} does not exist")

if __name__ == "__main__":
    main()
