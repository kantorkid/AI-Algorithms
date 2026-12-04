import numpy as np

# Read the original dataset
with open("data/optdigits-orig.windep", "r") as file:
    lines = file.read().splitlines()

# Locate the first row of binary image data
for i, line in enumerate(lines):
    if len(line) == 32 and all(pixel in "01" for pixel in line):
        lines = lines[i:]
        break

# Initialize input and target lists
inputs = []
targets = []

# Each sample contains 32 pixel rows and one label
for i in range(0, len(lines), 33):

    # Extract the 32 image rows
    image = lines[i:i + 32]

    # Flatten the image into 1024 features
    pixels = [int(pixel) for row in image for pixel in row]

    # Extract the digit label
    label = int(lines[i + 32].strip())

    # One-hot encode the target
    target = [0] * 10
    target[label] = 1

    # Store the encoded sample
    inputs.append(pixels)
    targets.append(target)

# Convert lists into NumPy arrays
inputs = np.array(inputs)
targets = np.array(targets)

# Save encoded data to CSV files
np.savetxt("data/inputs.csv", inputs, fmt="%d", delimiter=",")
np.savetxt("data/targets.csv", targets, fmt="%d", delimiter=",")

# Display encoding results
print("Encoding complete.")
print("Input shape:", inputs.shape)
print("Target shape:", targets.shape)
print("Total samples:", len(inputs))
print("First target:", targets[0])