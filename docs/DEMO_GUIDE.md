# 🎯 Demo Guide - Step by Step

## What This Demo Does

A complete machine learning workflow using Apache Spark:

1. **Create Data** → Generate synthetic classification data
2. **Load Data** → Load data into Spark
3. **Prepare Features** → Convert features to machine learning format
4. **Train Model** → Train a classification model
5. **Evaluate** → Test model performance
6. **Save Results** → Store model and predictions

## Understanding the Output

### Sample Data
- **100 samples** with 4 features each
- **Binary classification**: Class 0 vs Class 1
- **Features**: Random numbers (Class 0: lower values, Class 1: higher values)

### Model Performance
- **Logistic Regression** classifier
- **Feature scaling** for better performance
- **Expected accuracy**: 90-100% (synthetic data is well-separated)

### Generated Files
- `data/sample_data.csv` - Input dataset
- `models/logistic_regression_model/` - Trained model
- `output/predictions.csv` - Model predictions

## Running the Demo

```bash
# Quick start
./run_demo.sh

# Manual setup
./setup.sh
python spark_demo.py
```

## Key Concepts

### What is Spark?
- **Distributed computing** framework
- **Handles big data** efficiently
- **Machine learning** libraries built-in

### What is Classification?
- **Predicting categories** (like spam/not spam)
- **Binary**: 2 classes (0 or 1)
- **Multi-class**: More than 2 classes

### What is Logistic Regression?
- **Linear model** for classification
- **Outputs probability** between 0 and 1
- **Threshold**: >0.5 = Class 1, ≤0.5 = Class 0

## Customization

### Easy Changes
```python
# Dataset size
n_samples = 200  # Change from 100 to 200

# Model type
from pyspark.ml.classification import RandomForestClassifier
rf = RandomForestClassifier(featuresCol="scaled_features", labelCol="target")

# More features
'feature5': float(features[i, 4]),
'feature6': float(features[i, 5]),
```

## Troubleshooting

### Common Issues
- **Java not found**: Install Java 8 or 11
- **Memory issues**: Reduce dataset size
- **Import errors**: Check virtual environment activation

### Performance Tips
- **Small datasets**: Use local mode (default)
- **Large datasets**: Configure Spark memory settings
- **Production**: Use Spark cluster mode
