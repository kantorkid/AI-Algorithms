import numpy as np
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# Load encoded data
X = np.loadtxt("data/inputs.csv", delimiter=",")
y = np.loadtxt("data/targets.csv", delimiter=",")
y = np.argmax(y, axis=1)

# Use the same dataset split as the baseline experiment
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

# Number of principal components to evaluate
component_sizes = [32, 64, 128]

for size in component_sizes:

    print(f"\nTraining with {size} principal components...")

    # Initialize PCA
    pca = PCA(n_components=size, random_state=42)

    # Fit PCA using training data only
    X_train_pca = pca.fit_transform(X_train)

    # Transform validation and testing data
    X_val_pca = pca.transform(X_val)
    X_test_pca = pca.transform(X_test)

    # Initialize neural network
    model = MLPClassifier(
        hidden_layer_sizes=(100,),
        activation="relu",
        solver="adam",
        max_iter=500,
        random_state=42
    )

    # Train neural network
    model.fit(X_train_pca, y_train)

    # Calculate accuracy
    train_accuracy = accuracy_score(
        y_train, model.predict(X_train_pca)
    )

    val_accuracy = accuracy_score(
        y_val, model.predict(X_val_pca)
    )

    test_accuracy = accuracy_score(
        y_test, model.predict(X_test_pca)
    )

    # Calculate feature reduction
    reduction = 1 - (size / 1024)

    # Calculate retained variance
    variance = sum(pca.explained_variance_ratio_)

    # Display results
    print(f"Original features: 1024")
    print(f"Reduced features: {size}")
    print(f"Feature reduction: {reduction:.2%}")
    print(f"Explained variance: {variance:.2%}")
    print(f"Training accuracy: {train_accuracy:.2%}")
    print(f"Validation accuracy: {val_accuracy:.2%}")
    print(f"Testing accuracy: {test_accuracy:.2%}")
    print(f"Training iterations: {model.n_iter_}")
    print(f"Final loss: {model.loss_:.6f}")