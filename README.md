# Herramientas de Análisis de Ruido en Imágenes

Esta colección de scripts proporciona diferentes herramientas para analizar el ruido en imágenes. Cada script se enfoca en un tipo específico de análisis y visualización de ruido.

Se recomienda dejar las [opciones] como estan, o sea no agregar parametros para las opciones. Se recomienda agregar opciones solo si se quieren buscar otro tipo de resultados

## Requisitos

```bash
pip install numpy opencv-python matplotlib scipy
```

## Descripción de los Scripts

### 1. Analizador de Ruido en Bordes (`edge_noise_analyzer.py`)

**Propósito**: Analiza el ruido específicamente alrededor de los bordes en las imágenes.

**Cómo Ejecutar**:
```bash
python edge_noise_analyzer.py --input <ruta_entrada> --output <ruta_salida> [opciones]

Opciones:
--edge-threshold1 50    # Umbral inferior para detección de bordes
--edge-threshold2 150   # Umbral superior para detección de bordes
--edge-width 3         # Ancho de la región de borde a analizar
--noise-threshold 0.5  # Umbral para detección de ruido
```

**Proceso**:
1. Detecta bordes usando detección Canny
2. Crea una región alrededor de los bordes para análisis
3. Identifica ruido en estas regiones de borde
4. Resalta el ruido en rojo

**Interpretación de la Salida**:
- Los resaltados rojos muestran ruido alrededor de los bordes
- Más rojo significa más ruido en las regiones de borde
- Los bordes limpios deberían mostrar mínimo resaltado rojo

### 2. Analizador de Ruido en Áreas Planas (`plain_area_noise_analyzer.py`)

**Propósito**: Analiza el ruido en áreas planas/uniformes de las imágenes.

**Cómo Ejecutar**:
```bash
python plain_area_noise_analyzer.py --input <ruta_entrada> --output <ruta_salida> [opciones]

Opciones:
--block-size 64           # Tamaño de los bloques de análisis
--variance-threshold 500  # Umbral para detección de áreas planas
--noise-threshold 1       # Umbral para detección de ruido
```

**Proceso**:
1. Identifica áreas con textura/detalle mínimo
2. Analiza el ruido en estas áreas planas
3. Resalta el ruido detectado en rojo

**Interpretación de la Salida**:
- Las áreas rojas indican ruido en regiones planas
- Más rojo significa más ruido en áreas uniformes
- Las imágenes limpias deberían mostrar mínimo rojo en áreas planas

### 3. Histograma de Distribución de Ruido (`noise-distribution-histogram.py`)

**Propósito**: Crea un histograma que muestra la distribución de intensidades de ruido.

**Cómo Ejecutar**:
```bash
python noise-distribution-histogram.py --input <ruta_entrada> --output <ruta_salida> [opciones]

Opciones:
--kernel-size 5  # Tamaño del kernel de desenfoque gaussiano
--blur-sigma 0   # Valor sigma del desenfoque gaussiano
```

**Proceso**:
1. Extrae el ruido usando diferencia de desenfoque gaussiano
2. Crea un histograma de intensidades de ruido
3. Calcula estadísticas básicas

**Interpretación de la Salida**:
- Eje X: Intensidad del ruido (0-255)
- Eje Y: Porcentaje de píxeles (escala logarítmica)
- Cuadro de estadísticas muestra media, desviación estándar, mínimo, máximo
- Picos más altos indican niveles de ruido más comunes

### 4. Analizador de Espectro de Ruido (`noise-spectrum.py`)

**Propósito**: Analiza las características de frecuencia del ruido en la imagen.

**Cómo Ejecutar**:
```bash
python noise-spectrum.py --input <ruta_entrada> --output <ruta_salida> [opciones]

Opciones:
--kernel-size 5  # Tamaño del kernel de desenfoque gaussiano
--blur-sigma 0   # Valor sigma del desenfoque gaussiano
```

**Proceso**:
1. Extrae el ruido usando diferencia de desenfoque gaussiano
2. Realiza transformada de Fourier en el ruido
3. Crea visualización del espectro de frecuencia

**Interpretación de la Salida**:
- Centro: Ruido de baja frecuencia
- Bordes: Ruido de alta frecuencia
- Colores más brillantes: Componentes de frecuencia más fuertes
- Los patrones indican ruido estructurado

### 5. Análisis Completo de Ruido (`noise-graphic-analysis.py`)

**Propósito**: Análisis integral de ruido combinando múltiples técnicas de visualización.

**Cómo Ejecutar**:
```bash
python noise-graphic-analysis.py --input <ruta_entrada> --output <ruta_salida> [opciones]

Opciones:
--kernel-size 5     # Tamaño del kernel de desenfoque gaussiano
--blur-sigma 0      # Valor sigma del desenfoque gaussiano
--amplification 3.0 # Factor de amplificación del ruido
```

**Proceso**:
1. Realiza múltiples tipos de análisis de ruido
2. Crea panel de visualización integral
3. Genera estadísticas detalladas

**Interpretación de la Salida**:
- Múltiples paneles mostrando diferentes aspectos del ruido
- Incluye imagen original, visualización de ruido, espectro e histograma
- Proporciona estadísticas completas del ruido

### 6. Visualizador de Ruido Extraído (`extracted-noise.py`)

**Propósito**: Extrae y visualiza el ruido puro de las imágenes en escala de grises.

**Cómo Ejecutar**:
```bash
python extracted-noise.py --input <ruta_entrada> --output <ruta_salida> [opciones]

Opciones:
--kernel-size 5  # Tamaño del kernel de desenfoque gaussiano
--blur-sigma 0   # Valor sigma del desenfoque gaussiano
```

**Proceso**:
1. Extrae el ruido usando diferencia de desenfoque gaussiano
2. Normaliza el ruido para mejor visualización
3. Genera imagen en escala de grises del ruido puro

**Interpretación de la Salida**:
- Áreas más brillantes indican mayor presencia de ruido
- Áreas oscuras indican menos ruido
- La imagen resultante muestra el patrón de ruido directo
- Útil para identificar la distribución espacial del ruido

## Características Comunes

Todos los scripts soportan:
1. Procesamiento de imágenes individuales o directorios completos
2. Mantienen la estructura de directorios en la salida
3. Múltiples formatos de imagen (jpg, jpeg, png, bmp, tiff)
4. Procesamiento recursivo de directorios anidados

## Modos de Salida

Cada script puede procesar:
1. Imagen individual:
   ```bash
   python script.py --input ruta/a/imagen.jpg --output ruta/a/salida.png
   ```

2. Directorio de imágenes:
   ```bash
   python script.py --input ruta/a/carpeta_entrada --output ruta/a/carpeta_salida
   ```

## Consejos para el Análisis

- Niveles más altos de ruido mostrarán más rojo en las visualizaciones
- Compare resultados entre diferentes imágenes para niveles relativos de ruido
- Use el espectro de frecuencia para identificar patrones en el ruido
- Revise la distribución del histograma para entender la distribución de intensidad del ruido
- Observe las concentraciones de ruido alrededor de bordes vs áreas planas

---

[ENGLISH VERSION FOLLOWS]

---

# Image Noise Analysis Tools

This collection of scripts provides different tools for analyzing noise in images. Each script focuses on a specific type of noise analysis and visualization.

## Requirements

```bash
pip install numpy opencv-python matplotlib scipy
```

## Scripts Overview

### 1. Edge Noise Analyzer (`edge_noise_analyzer.py`)

**Purpose**: Analyzes noise specifically around edges in images.

**How to Run**:
```bash
python edge_noise_analyzer.py --input <input_path> --output <output_path> [options]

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

### 2. Plain Area Noise Analyzer (`plain_area_noise_analyzer.py`)

**Purpose**: Analyzes noise in plain/uniform areas of images.

**How to Run**:
```bash
python plain_area_noise_analyzer.py --input <input_path> --output <output_path> [options]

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