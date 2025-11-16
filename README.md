# Data Visualization Animation Project

A Python project that creates animated visualizations for two datasets: the classic Iris flower dataset and NVIDIA stock price data.

## Overview

This project generates two animated GIF files:
- **Iris Dataset**: An animated scatter plot showing the relationship between sepal length and width for three iris species
- **NVIDIA Stock**: An animated line chart displaying historical stock closing prices over time

## Features

- Automated data loading and cleaning
- Color-coded visualization for iris species (Setosa, Versicolor, Virginica)
- Data sampling optimization for large datasets
- Animated GIF generation with customizable frame rates
- Error handling for missing files and data validation

## Requirements

- Python 3.x
- pandas
- matplotlib
- Pillow (for GIF creation)

## Installation

Install the required dependencies:

```bash
pip install pandas matplotlib pillow
```

## Usage

Simply run the main script:

```bash
python main.py
```

The script will:
1. Process the Iris dataset and generate `iris_animation.gif`
2. Process the NVIDIA stock data and generate `nvidia_animation.gif`
3. Display a completion message

## Input Files

The script expects two data files in the same directory:

### iris.data
- Format: CSV without headers
- Columns: sepal_length, sepal_width, petal_length, petal_width, species
- Contains measurements for three iris species

### NVIDIA.csv
- Format: CSV with headers
- Required columns: `Date`, `Close/Last`
- Contains historical NVIDIA stock price data

## Output

Two animated GIF files are generated:

- `iris_animation.gif` - Scatter plot animation (20 fps, 50ms interval)
- `nvidia_animation.gif` - Line chart animation (30 fps, 20ms interval)

## Technical Details

### Iris Dataset Processing
- Creates a scatter plot with sepal length (x-axis) vs sepal width (y-axis)
- Each species is color-coded: Setosa (red), Versicolor (green), Virginica (blue)
- Points appear sequentially to create the animation effect
- Non-repeating animation with 150 total frames

### NVIDIA Dataset Processing
- Cleans price data by removing dollar signs and commas
- Converts date strings to datetime objects for proper plotting
- Implements data sampling (every 15th row) to optimize animation performance
- Creates a progressive line chart showing price trends over time
- Automatically formats date labels on the x-axis

## Error Handling

The script includes error handling for:
- Missing input files
- Invalid or missing required columns
- Data conversion errors
- GIF saving failures (e.g., missing Pillow library)

## Customization

You can modify the following parameters in the code:

- **Animation speed**: Adjust `interval` parameter in `FuncAnimation`
- **Frame rate**: Change `fps` parameter in `animation_obj.save()`
- **Data sampling**: Modify `iloc[::15]` to change sampling rate
- **Colors**: Update the `color_map` dictionary for iris species
- **Plot dimensions**: Change `figsize` parameter in `plt.subplots()`

## License

This project is open source and available for educational purposes.
