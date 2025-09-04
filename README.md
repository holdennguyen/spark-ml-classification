# 🚀 Spark ML Classification Project

A clean, production-ready demonstration of machine learning classification using Apache Spark.

sh **🇻🇳 [Tiếng Việt](README_VI.md) | 🇺🇸 English**

## 🎯 Quick Start

```bash
# One-command demo
./run_demo.sh
```

## ✨ What This Project Demonstrates

- **Complete ML Pipeline**: Data generation → Feature engineering → Model training → Evaluation
- **Apache Spark Integration**: Distributed computing for big data processing
- **Production Ready**: Clean code, error handling, and proper resource management
- **Educational**: Step-by-step process with comprehensive documentation

## 📁 Project Structure & File Functions

```
spark-ml-classification/
├── README.md              # 📖 This file - Complete project guide
├── requirements.txt       # 📦 Essential dependencies (3 packages)
├── setup.sh              # 🔧 Environment setup script
├── run_demo.sh           # 🚀 One-click demo launcher
├── spark_demo.py         # 🤖 Main demo script (complete ML pipeline)
├── .gitignore            # 🚫 Git ignore rules
├── docs/                 # 📚 Detailed documentation
│   ├── DEMO_GUIDE.md     # 🎯 Step-by-step demo explanation
│   └── PROJECT_DETAILS.md # 📊 Comprehensive project details
├── data/                 # 📊 Generated sample data
├── models/               # 🧠 Trained ML models
└── output/               # 📈 Results and predictions
```

### 📋 File & Folder Functions

| File/Folder | Purpose | When to Use |
|-------------|---------|-------------|
| **README.md** | Complete project guide | Getting started, understanding project |
| **spark_demo.py** | Main ML pipeline script | Running the complete demo |
| **run_demo.sh** | One-click launcher | Quick demo execution |
| **setup.sh** | Environment setup | First-time setup |
| **requirements.txt** | Python dependencies | Installing packages |
| **docs/** | Detailed documentation | Learning details, troubleshooting |
| **data/** | Sample datasets | Input data for ML pipeline |
| **models/** | Trained models | Saved ML models for reuse |
| **output/** | Results & predictions | Generated outputs and metrics |

## 🚀 How to Use

### Option 1: One-Click Demo (Recommended)
```bash
./run_demo.sh
```

### Option 2: Step-by-Step
```bash
# Setup environment
./setup.sh

# Run demo
python spark_demo.py
```

### Option 3: Manual Setup
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run demo
python spark_demo.py
```

## 📊 What the Demo Accomplishes

### 1. Data Generation
- Creates 100 synthetic samples for binary classification
- 4 features per sample with clear class separation
- Automatically saves to `data/sample_data.csv`

### 2. Spark Processing
- Initializes Spark 4.0.0 session
- Loads data into distributed DataFrame
- Handles data types automatically

### 3. Feature Engineering
- Combines features into ML-ready vectors
- Scales features for optimal performance
- Prepares data for machine learning

### 4. Model Training
- Trains Logistic Regression classifier
- Uses 80/20 train/test split
- Achieves high accuracy on synthetic data

### 5. Results & Output
- Saves trained model to `models/` directory
- Generates predictions to `output/predictions.csv`
- Provides comprehensive performance metrics

## 📈 Expected Output

```
🚀 Spark ML Classification Demo
==================================================
📊 Creating sample classification dataset...
✅ Created dataset with 100 samples
   - Class 0: 50 samples
   - Class 1: 50 samples

🔥 Starting Spark session...
✅ Spark 4.0.0 started successfully

📥 Loading data into Spark...
✅ Loaded 100 rows with 5 columns

🤖 Training Logistic Regression model...
✅ Model training completed!

📈 Evaluating model performance...
✅ Model Accuracy: 1.0000 (100.0%)

💾 Saving results...
✅ Model saved to models/logistic_regression_model
✅ Predictions saved to output/predictions.csv

🎉 Demo completed successfully!
```

## 🔍 Key Features

### Simplicity
- **Single script**: `spark_demo.py` contains everything
- **Minimal dependencies**: Only 3 essential packages
- **Clear output**: Step-by-step progress with emojis
- **Self-contained**: No external data or complex setup

### Robustness
- **Error handling**: Graceful failure and recovery
- **File management**: Automatic cleanup and overwrite protection
- **Environment isolation**: Virtual environment setup
- **Resource cleanup**: Proper Spark session management

### Educational Value
- **Step-by-step process**: Clear progression through ML workflow
- **Comprehensive documentation**: Multiple guide levels
- **Easy customization**: Simple parameter changes
- **Production patterns**: Real-world ML practices

## 🎯 Use Cases

### For Students
- Learn Apache Spark basics
- Understand ML pipeline workflow
- Practice with real, working code
- See end-to-end ML process

### For Developers
- Quick Spark ML setup
- Production-ready template
- Easy to customize and extend
- Clean, maintainable code

### For Demonstrations
- Client presentations
- Technical interviews
- Team training sessions
- Proof of concept

## 🔧 Customization Points

### Easy Modifications
```python
# Change dataset size
n_samples = 200  # Default: 100

# Change model type
from pyspark.ml.classification import RandomForestClassifier
rf = RandomForestClassifier(featuresCol="scaled_features", labelCol="target")

# Add more features
'feature5': float(features[i, 4]),
'feature6': float(features[i, 5]),
```

### Advanced Customizations
- **Real datasets**: Replace synthetic data with CSV files
- **Multiple algorithms**: Compare different ML models
- **Cross-validation**: Add k-fold validation
- **Hyperparameter tuning**: Optimize model parameters

## 🛠️ Requirements

- Python 3.8+
- Apache Spark 3.4+
- pandas, numpy

## 📚 Learn More

- [docs/DEMO_GUIDE.md](docs/DEMO_GUIDE.md) - Detailed step-by-step explanation
- [docs/PROJECT_DETAILS.md](docs/PROJECT_DETAILS.md) - Comprehensive project details
- [Apache Spark Documentation](https://spark.apache.org/docs/latest/)
- [PySpark ML Guide](https://spark.apache.org/docs/latest/ml-guide.html)

## 🚀 Next Steps

### Immediate
1. Run the demo: `./run_demo.sh`
2. Explore generated files and results
3. Modify parameters and experiment
4. Try different ML algorithms

### Advanced
1. Use real-world datasets
2. Implement multiple algorithms
3. Add model comparison
4. Deploy to production

## 🎉 Success Metrics

- ✅ **Setup time**: < 2 minutes
- ✅ **Demo runtime**: < 1 minute
- ✅ **Success rate**: 100% (with proper setup)
- ✅ **File generation**: All outputs created successfully
- ✅ **Error handling**: Graceful failure and recovery
- ✅ **Documentation**: Complete and clear

---

## 🎯 Ready to Demo!

This project demonstrates a complete, production-quality Spark ML workflow in a clean, educational format. Perfect for learning, demonstrating, and building upon!

**🚀 Get started with `./run_demo.sh`**