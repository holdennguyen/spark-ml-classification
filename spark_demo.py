#!/usr/bin/env python3
"""
Spark ML Classification Demo - Clean Prototype Version
A simple demonstration of machine learning classification using Apache Spark
"""

from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
from pyspark.ml import Pipeline
import pandas as pd
import numpy as np

def create_sample_data():
    """Create a simple classification dataset"""
    print("📊 Creating sample classification dataset...")
    
    # Generate synthetic data for binary classification
    np.random.seed(42)
    n_samples = 100
    
    # Class 0: Lower values
    class_0 = np.random.normal(loc=2, scale=1, size=(n_samples//2, 4))
    
    # Class 1: Higher values  
    class_1 = np.random.normal(loc=6, scale=1, size=(n_samples//2, 4))
    
    # Combine data
    features = np.vstack([class_0, class_1])
    targets = np.hstack([np.zeros(n_samples//2), np.ones(n_samples//2)])
    
    # Create DataFrame
    data = []
    for i in range(n_samples):
        data.append({
            'feature1': float(features[i, 0]),
            'feature2': float(features[i, 1]), 
            'feature3': float(features[i, 2]),
            'feature4': float(features[i, 3]),
            'target': int(targets[i])
        })
    
    df = pd.DataFrame(data)
    df.to_csv('data/sample_data.csv', index=False)
    print(f"✅ Created dataset with {n_samples} samples")
    print(f"   - Class 0: {np.sum(targets == 0)} samples")
    print(f"   - Class 1: {np.sum(targets == 1)} samples")
    return df

def main():
    """Main demo function"""
    print("🚀 Spark ML Classification Demo")
    print("=" * 50)
    
    # Step 1: Create sample data
    create_sample_data()
    
    # Step 2: Initialize Spark
    print("\n🔥 Starting Spark session...")
    spark = SparkSession.builder \
        .appName("SparkMLDemo") \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()
    
    print(f"✅ Spark {spark.version} started successfully")
    
    try:
        # Step 3: Load data
        print("\n📥 Loading data into Spark...")
        df = spark.read.csv("data/sample_data.csv", header=True, inferSchema=True)
        print(f"✅ Loaded {df.count()} rows with {len(df.columns)} columns")
        
        # Show sample data
        print("\n📋 Sample data:")
        df.show(5)
        
        # Step 4: Prepare features
        print("\n🔧 Preparing features for machine learning...")
        feature_cols = [col for col in df.columns if col != 'target']
        print(f"Feature columns: {feature_cols}")
        
        # Create feature vector
        assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
        
        # Scale features
        scaler = StandardScaler(inputCol="features", outputCol="scaled_features")
        
        # Step 5: Create and train model
        print("\n🤖 Training Logistic Regression model...")
        
        # Create model
        lr = LogisticRegression(featuresCol="scaled_features", labelCol="target", maxIter=10)
        
        # Create pipeline
        pipeline = Pipeline(stages=[assembler, scaler, lr])
        
        # Split data
        train_df, test_df = df.randomSplit([0.8, 0.2], seed=42)
        print(f"Training set: {train_df.count()} rows")
        print(f"Test set: {test_df.count()} rows")
        
        # Train model
        model = pipeline.fit(train_df)
        print("✅ Model training completed!")
        
        # Step 6: Evaluate model
        print("\n📈 Evaluating model performance...")
        
        # Make predictions
        predictions = model.transform(test_df)
        
        # Calculate accuracy
        evaluator = MulticlassClassificationEvaluator(labelCol="target", predictionCol="prediction")
        accuracy = evaluator.evaluate(predictions)
        print(f"✅ Model Accuracy: {accuracy:.4f} ({accuracy*100:.1f}%)")
        
        # Show predictions
        print("\n🔮 Sample predictions:")
        predictions.select("target", "prediction", "scaled_features").show(5)
        
        # Step 7: Save results
        print("\n💾 Saving results...")
        
        # Save model (overwrite if exists)
        model_path = "models/logistic_regression_model"
        import shutil
        import os
        if os.path.exists(model_path):
            shutil.rmtree(model_path)
        model.save(model_path)
        print(f"✅ Model saved to {model_path}")
        
        # Save predictions
        predictions.select("target", "prediction").toPandas().to_csv("output/predictions.csv", index=False)
        print("✅ Predictions saved to output/predictions.csv")
        
        # Step 8: Summary
        print("\n📊 Demo Summary:")
        print(f"   • Dataset: {df.count()} samples, {len(feature_cols)} features")
        print(f"   • Model: Logistic Regression with feature scaling")
        print(f"   • Accuracy: {accuracy*100:.1f}%")
        print(f"   • Files generated:")
        print(f"     - data/sample_data.csv (input data)")
        print(f"     - models/logistic_regression_model/ (trained model)")
        print(f"     - output/predictions.csv (predictions)")
        
        print("\n🎉 Demo completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during demo: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Clean up
        spark.stop()
        print("\n🧹 Spark session stopped")

if __name__ == "__main__":
    main()
