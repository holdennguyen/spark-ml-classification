from pyspark.sql import SparkSession
import os

def get_spark_session(app_name="SparkMLClassification", master="local[*]"):
    """Create and configure Spark session"""
    spark = SparkSession.builder \
        .appName(app_name) \
        .master(master) \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .config("spark.sql.adaptive.skewJoin.enabled", "true") \
        .getOrCreate()
    
    return spark

def stop_spark_session(spark):
    """Stop Spark session"""
    if spark:
        spark.stop()
