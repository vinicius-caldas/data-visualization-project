import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import re

# --- Global Constants ---
# Define file paths and column names for easy access
IRIS_FILE_PATH = 'iris.data'
IRIS_COLUMNS = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']
NVIDIA_FILE_PATH = 'NVIDIA.csv'

# --- Question 1: Iris Dataset ---

def process_iris_dataset():
    """
    Loads the Iris dataset and generates an animated scatter plot.
    """
    
    # Try to load the CSV file. 'header=None' as the .data file lacks a header
    try:
        iris_data = pd.read_csv(IRIS_FILE_PATH, header=None, names=IRIS_COLUMNS)
    except FileNotFoundError:
        # If the file isn't found, notify the user and stop the function
        print(f"Error Q1: File '{IRIS_FILE_PATH}' not found.")
        return None

    # Map each flower species to a specific color for the plot
    color_map = {
        'Iris-setosa': 'red',
        'Iris-versicolor': 'green',
        'Iris-virginica': 'blue'
    }
    # Create a new 'colors' column in the DataFrame based on the 'species' column
    colors = iris_data['species'].map(color_map)

    # --- Plot Setup (Matplotlib) ---
    # Create the "figure" (fig) and "axes" (ax) for the plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_title('Iris Dataset Animation (Sepal Length vs. Width)')
    ax.set_xlabel('Sepal Length')
    ax.set_ylabel('Sepal Width')

    # Set the X and Y axis limits to prevent the plot from "jumping"
    # Uses the min/max data values with a small margin
    ax.set_xlim(iris_data['sepal_length'].min() - 0.5, iris_data['sepal_length'].max() + 0.5)
    ax.set_ylim(iris_data['sepal_width'].min() - 0.5, iris_data['sepal_width'].max() + 0.5)

    # Add the legend. Create "dummy" points off-screen for each color/species
    for species_name, color in color_map.items():
        ax.scatter([], [], c=color, label=species_name)
    ax.legend()

    # --- Animation Logic ---
    
    # This function will be called for each animation "frame"
    # The 'i' parameter is the frame number (from 0 to 'frames'-1)
    def animate_iris(i):
        # Ensure 'i' doesn't exceed the number of data rows
        if i < len(iris_data):
            # Draw a single scatter point at the [i] position from the data
            ax.scatter(
                iris_data['sepal_length'].iloc[i],  # Get value from row 'i'
                iris_data['sepal_width'].iloc[i],   # Get value from row 'i'
                color=colors.iloc[i],             # Get the corresponding color
                alpha=0.7                         # Make the point slightly transparent
            )
        return ax,  # Return the plot object

    # Create the animation object
    animation_obj = FuncAnimation(
        fig,                 # The plot figure
        animate_iris,        # The function that draws each frame
        frames=len(iris_data), # Total number of frames (1 frame per data row)
        interval=50,         # Interval between frames (in milliseconds)
        blit=False,          # 'blit=False' is simpler and works well for scatter
        repeat=False         # The animation does not loop
    )

    # --- Saving the GIF ---
    output_filename = 'iris_animation.gif'
    try:
        # Try to save the animation as a GIF file
        # 'writer='pillow'' specifies the library to use for GIF creation
        animation_obj.save(output_filename, writer='pillow', fps=20)
    except Exception as e:
        # If it fails (e.g., 'Pillow' not installed), notify the user
        print(f"\n--- ERROR SAVING GIF (Question 1) ---")
        print(f"An error occurred: {e}")
        print("Please install 'Pillow': pip install Pillow")
        
    plt.close(fig)  # Close the figure to free up memory

# --- Question 2: NVIDIA Dataset ---

def process_nvidia_dataset():
    """
    Loads the NVIDIA dataset and generates an animated line plot.
    """
    try:
        # Load the NVIDIA CSV
        nvidia_data = pd.read_csv(NVIDIA_FILE_PATH)
    except FileNotFoundError:
        print(f"Error Q2: File '{NVIDIA_FILE_PATH}' not found.")
        return None

    # Define the price column name (based on the user-provided image)
    price_col = 'Close/Last'
    
    # Check if the required columns ('Date' and 'Close/Last') exist
    if 'Date' not in nvidia_data.columns or price_col not in nvidia_data.columns:
        print(f"Error Q2: CSV must have 'Date' and '{price_col}' columns.")
        return None
        
    # --- Data Cleaning and Preparation ---
    
    # Convert 'Date' column from text to datetime objects (essential for plotting)
    nvidia_data['Date'] = pd.to_datetime(nvidia_data['Date'])
    
    # Clean the price column:
    # 1. Convert to string (.astype(str))
    # 2. Remove '$' and ',' characters using regex (.str.replace)
    # 3. Convert the clean result to a number (.to_numeric)
    # 'errors='coerce'' turns any invalid conversion values into 'NaN' (Not a Number)
    nvidia_data[price_col] = pd.to_numeric(
        nvidia_data[price_col].astype(str).str.replace(r'[$,]', '', regex=True),
        errors='coerce'
    )
    
    # Remove any rows that have 'NaN' in 'Date' or 'Close/Last'
    nvidia_data = nvidia_data.dropna(subset=['Date', price_col])
    # Ensure data is sorted by date
    nvidia_data = nvidia_data.sort_values(by='Date')

    # --- Optimization ---
    # The dataset has 2500+ rows, which is very slow to animate.
    # This line "samples" the data, taking only 1 row every 15.
    # 'iloc[::15]' performs the sampling.
    # This reduces frames from 2500+ to ~167, making animation much faster.
    aux_data = nvidia_data.iloc[::15].reset_index(drop=True)

    # Check if any data remains after cleaning and sampling
    if aux_data.empty:
        print(f"Error Q2: No valid data found after cleaning/sampling.")
        return None

    # --- Plot Setup (Matplotlib) ---
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_title('NVIDIA Stock Price Animation')
    ax.set_xlabel('Date')
    ax.set_ylabel(f'Closing Price ({price_col})')
    
    # Set axis limits using the filtered data (aux_data)
    ax.set_xlim(aux_data['Date'].min(), aux_data['Date'].max())
    ax.set_ylim(aux_data[price_col].min() * 0.95, aux_data[price_col].max() * 1.05)
    
    # Automatically format the x-axis to display dates nicely
    fig.autofmt_xdate()

    # Create an empty line object. This line will be "filled" by the animation.
    line, = ax.plot([], [], lw=2, color='blue')

    # --- Animation Logic ---
    
    # Initialization function: sets the initial state (an empty line)
    def init_animation():
        line.set_data([], [])
        return line,

    # Function that draws each frame
    def animate_nvidia(i):
        # Get all data *up to* frame 'i'
        x_data = aux_data['Date'].iloc[:i+1]
        y_data = aux_data[price_col].iloc[:i+1]
        # Update the line's data with the new points
        line.set_data(x_data, y_data)
        return line,

    # Create the animation object
    animation_obj = FuncAnimation(
        fig,
        animate_nvidia,      # Function to update the line
        init_func=init_animation, # Function to "clear" the plot
        frames=len(aux_data),  # Number of frames (based on optimized data)
        interval=20,           # Faster interval
        blit=True,             # 'blit=True' improves performance for line animations
        repeat=False
    )

    # --- Saving the GIF ---
    output_filename = 'nvidia_animation.gif'
    try:
        animation_obj.save(output_filename, writer='pillow', fps=30)
    except Exception as e:
        print(f"\n--- ERROR SAVING GIF (Question 2) ---")
        print(f"An error occurred: {e}")
        print("Please install 'Pillow': pip install Pillow")

    plt.close(fig)  # Free up memory

# --- Main Execution ---
# The 'if __name__ == "__main__":' check ensures this code
# only runs when the script is executed directly.
if __name__ == "__main__":
    process_iris_dataset()
    process_nvidia_dataset()
    print("Execution finished. Check for .gif files.")