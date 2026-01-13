# Image Noise Analysis Tools

This collection of scripts provides different tools for analyzing noise in images. Each script focuses on a specific type of noise analysis and visualization.

**Note**: It is recommended to keep the default [options] as they are, meaning do not add parameters to the options. Only add options if you want to search for different types of results.

## Requirements

```bash
pip install numpy opencv-python matplotlib scipy
```

## Scripts Overview

### 1. Edge Noise Analyzer (`edge-noise-analyzer.py`)

**Purpose**: Analyzes noise specifically around edges in images.

**How to Run**:
```bash
python edge-noise-analyzer.py --input <input_path> --output <output_path> [options]

Options:
--edge-threshold1 50    # Lower threshold for edge detection
--edge-threshold2 150   # Upper threshold for edge detection
--edge-width 3         # Width of edge region to analyze
--noise-threshold 0.5  # Threshold for noise detection
```

**Process**:
1. Detects edges using Canny edge detection
2. Creates a region around edges for analysis
3. Identifies noise in these edge regions
4. Highlights noise in red

**Output Interpretation**:
- Red highlights show noise around edges
- More red means more noise in edge regions
- Clean edges should show minimal red highlighting

### 2. Plain Area Noise Analyzer (`plain-area-noise-analyzer.py`)

**Purpose**: Analyzes noise in plain/uniform areas of images.

**How to Run**:
```bash
python plain-area-noise-analyzer.py --input <input_path> --output <output_path> [options]

Options:
--block-size 64           # Size of analysis blocks
--variance-threshold 500  # Threshold for plain area detection
--noise-threshold 1       # Threshold for noise detection
```

**Process**:
1. Identifies areas with minimal texture/detail
2. Analyzes noise in these plain areas
3. Highlights detected noise in red

**Output Interpretation**:
- Red areas indicate noise in plain regions
- More red means more noise in uniform areas
- Clean images should show minimal red in plain areas

### 3. Noise Distribution Histogram (`noise-distribution-histogram.py`)

**Purpose**: Creates a histogram showing the distribution of noise intensities.

**How to Run**:
```bash
python noise-distribution-histogram.py --input <input_path> --output <output_path> [options]

Options:
--kernel-size 5  # Gaussian blur kernel size
--blur-sigma 0   # Gaussian blur sigma value
```

**Process**:
1. Extracts noise using Gaussian blur difference
2. Creates a histogram of noise intensities
3. Calculates basic statistics

**Output Interpretation**:
- X-axis: Noise intensity (0-255)
- Y-axis: Percentage of pixels (log scale)
- Statistics box shows mean, std dev, min, max
- Taller peaks indicate more common noise levels

### 4. Noise Spectrum Analyzer (`noise-spectrum.py`)

**Purpose**: Analyzes the frequency characteristics of image noise.

**How to Run**:
```bash
python noise-spectrum.py --input <input_path> --output <output_path> [options]

Options:
--kernel-size 5  # Gaussian blur kernel size
--blur-sigma 0   # Gaussian blur sigma value
```

**Process**:
1. Extracts noise using Gaussian blur difference
2. Performs Fourier transform on noise
3. Creates frequency spectrum visualization

**Output Interpretation**:
- Center: Low-frequency noise
- Edges: High-frequency noise
- Brighter colors: Stronger frequency components
- Patterns indicate structured noise

### 5. Complete Noise Analysis (`noise-graphic-analysis.py`)

**Purpose**: Comprehensive noise analysis combining multiple visualization techniques.

**How to Run**:
```bash
python noise-graphic-analysis.py --input <input_path> --output <output_path> [options]

Options:
--kernel-size 5     # Gaussian blur kernel size
--blur-sigma 0      # Gaussian blur sigma value
--amplification 3.0 # Noise amplification factor
```

**Process**:
1. Performs multiple types of noise analysis
2. Creates comprehensive visualization panel
3. Generates detailed statistics

**Output Interpretation**:
- Multiple panels showing different aspects of noise
- Includes original image, noise visualization, spectrum, and histogram
- Provides comprehensive noise statistics

### 6. Extracted Noise Visualizer (`extracted-noise.py`)

**Purpose**: Extracts and visualizes pure noise from images in grayscale.

**How to Run**:
```bash
python extracted-noise.py --input <input_path> --output <output_path> [options]

Options:
--kernel-size 5  # Gaussian blur kernel size
--blur-sigma 0   # Gaussian blur sigma value
```

**Process**:
1. Extracts noise using Gaussian blur difference
2. Normalizes noise for better visualization
3. Generates grayscale image of pure noise

**Output Interpretation**:
- Brighter areas indicate higher noise presence
- Darker areas indicate less noise
- Resulting image shows direct noise pattern
- Useful for identifying spatial distribution of noise

## Common Features

All scripts support:
1. Processing single images or entire directories
2. Maintaining directory structure in output
3. Multiple image formats (jpg, jpeg, png, bmp, tiff)
4. Recursive processing of nested directories

## Output Modes

Each script can process:
1. Single image:
   ```bash
   python script.py --input path/to/image.jpg --output path/to/output.png
   ```

2. Directory of images:
   ```bash
   python script.py --input path/to/input_folder --output path/to/output_folder
   ```

## Tips for Analysis

- Higher noise levels will show more red in visualizations
- Compare results across different images for relative noise levels
- Use frequency spectrum to identify patterns in noise
- Check histogram spread to understand noise intensity distribution
- Look for noise concentrations around edges vs plain areas 