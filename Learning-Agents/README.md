# Learning Agents — Handwritten Digit Recognition

## Overview

This project implements a pattern recognition neural network to classify handwritten digits (0–9). The objective is to evaluate how different hidden layer sizes affect neural network performance and investigate the effectiveness of dimensionality reduction using Principal Component Analysis (PCA).

Developed for CS480 — Introduction to Artificial Intelligence, Module 6: Learning Agents.

## Dataset

The Optical Recognition of Handwritten Digits dataset was obtained from the UCI Machine Learning Repository.

- Total samples: 1,797
- Image dimensions: 32 × 32 pixels
- Input features: 1,024
- Output classes: 10
- Pixel values: Binary (0 or 1)

Dataset source:
https://archive.ics.uci.edu/ml/machine-learning-databases/optdigits/optdigits-orig.windep.Z

## Requirements

- Python 3
- NumPy
- Scikit-learn
- Matplotlib

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install numpy scikit-learn matplotlib
```

## Execution Instructions

Python is an interpreted programming language, so no separate compilation step is required.

### Task 1: Data Encoding

Download and decompress the dataset:

```bash
uncompress optdigits-orig.windep.Z
```

Place the decompressed file inside the `data/` directory.

Execute the encoding program:

```bash
python3 encode.py
```

The program flattens each 32 × 32 image into 1,024 input features and applies one-hot encoding to the target classifications.

Generated files:

- `data/inputs.csv`
- `data/targets.csv`

### Task 2: Neural Network Training

Execute:

```bash
python3 train.py
```

The program trains three multilayer perceptron neural networks with 10, 100, and 500 hidden nodes.

Network configuration:

- Input layer: 1,024 nodes
- Hidden layer: 10, 100, or 500 nodes
- Output layer: 10 nodes
- Activation function: ReLU
- Optimizer: Adam
- Maximum iterations: 500
- Random state: 42

Dataset distribution:

| Dataset | Percentage | Samples |
|---|---:|---:|
| Training | 70% | 1,257 |
| Validation | 15% | 270 |
| Testing | 15% | 270 |

### Neural Network Results

| Hidden Nodes | Training Accuracy | Validation Accuracy | Testing Accuracy | Iterations |
|---:|---:|---:|---:|---:|
| 10 | 100.00% | 96.30% | 95.93% | 203 |
| 100 | 100.00% | 97.04% | 98.15% | 74 |
| 500 | 100.00% | 97.04% | 98.52% | 51 |

The 500-node network achieved the highest testing accuracy, while the 100-node network provided a balance between classification performance and model complexity.

## Sample Solutions

The program generates an image displaying ten handwritten digits alongside their actual and predicted classifications.

![Sample Predictions](results/sample_predictions.png)

## Bonus: Feature Reduction

Principal Component Analysis (PCA) was implemented to reduce the number of input features while maintaining classification accuracy.

Execute:

```bash
python3 feature_reduction.py
```

Each PCA experiment uses a neural network containing 100 hidden nodes.

| Input Features | Feature Reduction | Explained Variance | Validation Accuracy | Testing Accuracy |
|---:|---:|---:|---:|---:|
| 1,024 | 0.00% | 100.00% | 97.04% | 98.15% |
| 32 | 96.88% | 72.28% | 96.67% | 98.15% |
| 64 | 93.75% | 80.04% | 96.30% | 98.15% |
| 128 | 87.50% | 86.81% | 97.41% | 97.41% |

The 32-component PCA configuration reduced the number of input features by 96.88% while maintaining the baseline testing accuracy of 98.15%.

## Project Structure

```text
Learning-Agents/
├── data/
│   ├── optdigits-orig.windep
│   ├── inputs.csv
│   └── targets.csv
├── results/
│   └── sample_predictions.png
├── encode.py
├── train.py
├── feature_reduction.py
├── requirements.txt
└── README.md
```

## Conclusion

The experiments demonstrate that neural networks can effectively recognize handwritten digits and that increasing hidden layer size can improve classification performance. Furthermore, PCA substantially reduced input dimensionality without decreasing observed testing accuracy in the 32-component and 64-component configurations.