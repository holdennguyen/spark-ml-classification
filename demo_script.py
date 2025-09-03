#!/usr/bin/env python3
"""
Interactive Demo Script for Spark ML Classification Project
This script demonstrates the core functionality step by step.
"""

import sys
import os
sys.path.append('src')

from utils.spark_config import get_spark_session, stop_spark_session
from utils.data_loader import DataLoader
import pandas as pd
import numpy as np
from pyspark.sql.functions import col, when
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
from pyspark.ml import Pipeline

def main():
    print("🚀 Spark ML Classification Project Demo")
    print("=" * 50)
    
    # Step 1: Initialize Spark
    print("\n📊 Step 1: Initializing Spark Session...")
    spark = get_spark_session("DemoApp")
    print(f"✅ Spark version: {spark.version}")
    print(f"✅ App name: {spark.conf.get('spark.app.name')}")
    
    try:
        # Step 2: Load Sample Data
        print("\n📥 Step 2: Loading Sample Data...")
        data_loader = DataLoader(spark)
        
        # Load CSV data
        df = data_loader.load_csv("data/raw/sample_data.csv", header=True, inferSchema=True)
        print(f"✅ Dataset loaded: {df.count()} rows, {len(df.columns)} columns")
        
        # Show schema
        print("\n📋 Dataset Schema:")
        df.printSchema()
        
        # Show sample data
        print("\n📊 Sample Data:")
        df.show(5)
        
        # Step 3: Data Preprocessing
        print("\n🔧 Step 3: Data Preprocessing...")
        
        # Separate features and target
        feature_cols = [col for col in df.columns if col != 'target']
        print(f"Feature columns: {feature_cols}")
        
        # Create feature vector
        assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
        
        # Scale features
        scaler = StandardScaler(inputCol="features", outputCol="scaled_features")
        
        # Step 4: Model Training
        print("\n🤖 Step 4: Model Training...")
        
        # Create logistic regression model
        lr = LogisticRegression(featuresCol="scaled_features", labelCol="target")
        
        # Create pipeline
        pipeline = Pipeline(stages=[assembler, scaler, lr])
        
        # Split data
        train_df, test_df = df.randomSplit([0.8, 0.2], seed=42)
        print(f"Training set: {train_df.count()} rows")
        print(f"Test set: {test_df.count()} rows")
        
        # Train model
        print("Training logistic regression model...")
        model = pipeline.fit(train_df)
        print("✅ Model training completed!")
        
        # Step 5: Model Evaluation
        print("\n📈 Step 5: Model Evaluation...")
        
        # Make predictions
        predictions = model.transform(test_df)
        
        # Evaluate model
        evaluator = MulticlassClassificationEvaluator(labelCol="target", predictionCol="prediction")
        accuracy = evaluator.evaluate(predictions)
        print(f"✅ Model Accuracy: {accuracy:.4f}")
        
        # Show predictions
        print("\n🔮 Predictions vs Actual:")
        predictions.select("target", "prediction", "features").show(5)
        
        # Step 6: Save Results
        print("\n💾 Step 6: Saving Results...")
        
        # Save processed data
        processed_df = model.transform(df)
        data_loader.save_parquet(processed_df, "data/processed/processed_data.parquet")
        print("✅ Processed data saved to data/processed/processed_data.parquet")
        
        # Save model
        model_path = "results/models/logistic_regression_model"
        model.save(model_path)
        print(f"✅ Model saved to {model_path}")
        
        # Step 7: Summary Statistics
        print("\n📊 Step 7: Summary Statistics...")
        
        # Convert to pandas for easier analysis
        pandas_df = df.toPandas()
        
        print(f"Dataset shape: {pandas_df.shape}")
        print(f"Target distribution:\n{pandas_df['target'].value_counts()}")
        print(f"Feature statistics:\n{pandas_df.describe()}")
        
        print("\n🎉 Demo completed successfully!")
        print("\n📁 Generated files:")
        print("  - data/processed/processed_data.parquet")
        print("  - results/models/logistic_regression_model/")
        
    except Exception as e:
        print(f"❌ Error during demo: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Clean up
        stop_spark_session(spark)
        print("\n🧹 Spark session stopped")

if __name__ == "__main__":
    main()
