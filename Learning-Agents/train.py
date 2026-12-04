import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# Load encoded data
X = np.loadtxt("data/inputs.csv", delimiter=",")
y = np.loadtxt("data/targets.csv", delimiter=",")

# Convert one-hot targets back into digit labels
y = np.argmax(y, axis=1)

# Split into 70% training and 30% temporary data
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Split temporary data into validation and testing
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

# Display dataset sizes
print("Training samples:", len(X_train))
print("Validation samples:", len(X_val))
print("Testing samples:", len(X_test))


# Required hidden layer sizes
hidden_sizes = [10, 100, 500]

# Store experimental results
results = []

# Train a network for each hidden layer size
for size in hidden_sizes:

    print(f"\nTraining network with {size} hidden nodes...")

    # Initialize neural network
    model = MLPClassifier(
        hidden_layer_sizes=(size,),
        activation="relu",
        solver="adam",
        max_iter=500,
        random_state=42
    )

    # Train the network
    model.fit(X_train, y_train)

    # Generate predictions
    train_predictions = model.predict(X_train)
    val_predictions = model.predict(X_val)
    test_predictions = model.predict(X_test)

    # Calculate accuracy
    train_accuracy = accuracy_score(y_train, train_predictions)
    val_accuracy = accuracy_score(y_val, val_predictions)
    test_accuracy = accuracy_score(y_test, test_predictions)

    # Store results
    results.append([
        size,
        train_accuracy,
        val_accuracy,
        test_accuracy
    ])

    # Display results
    print(f"Hidden nodes: {size}")
    print(f"Training accuracy: {train_accuracy:.2%}")
    print(f"Validation accuracy: {val_accuracy:.2%}")
    print(f"Testing accuracy: {test_accuracy:.2%}")
    print(f"Training iterations: {model.n_iter_}")
    print(f"Final loss: {model.loss_:.6f}")


    import matplotlib.pyplot as plt
import os

# Create results directory
os.makedirs("results", exist_ok=True)

# Display 10 sample predictions from the 500-node network
fig, axes = plt.subplots(2, 5, figsize=(12, 5))

for i, ax in enumerate(axes.flat):

    # Reshape the feature vector into a 32x32 image
    image = X_test[i].reshape(32, 32)

    # Retrieve actual and predicted classifications
    actual = y_test[i]
    predicted = test_predictions[i]

    # Display handwritten digit
    ax.imshow(image, cmap="gray")

    # Green for correct predictions, red for incorrect
    color = "green" if actual == predicted else "red"

    ax.set_title(
        f"Actual: {actual}\nPredicted: {predicted}",
        color=color
    )

    ax.axis("off")

plt.suptitle("Handwritten Digit Recognition - 500 Hidden Nodes")
plt.tight_layout()

# Save sample predictions
plt.savefig("results/sample_predictions.png", dpi=300)
plt.close()