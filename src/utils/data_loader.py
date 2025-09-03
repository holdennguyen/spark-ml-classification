from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.types import StructType
import os

class DataLoader:
    def __init__(self, spark: SparkSession):
        self.spark = spark
    
    def load_csv(self, path: str, schema: StructType = None, **options) -> DataFrame:
        """Load CSV data"""
        return self.spark.read.csv(path, schema=schema, **options)
    
    def load_parquet(self, path: str) -> DataFrame:
        """Load Parquet data"""
        return self.spark.read.parquet(path)
    
    def load_json(self, path: str, schema: StructType = None) -> DataFrame:
        """Load JSON data"""
        return self.spark.read.json(path, schema=schema)
    
    def save_parquet(self, df: DataFrame, path: str, mode="overwrite"):
        """Save DataFrame as Parquet"""
        df.write.mode(mode).parquet(path)
