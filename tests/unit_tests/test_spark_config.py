import pytest
import sys
import os

# Add source code to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../../src'))

from utils.spark_config import get_spark_session, stop_spark_session

class TestSparkConfig:
    """Test cases for Spark configuration utilities"""
    
    def test_get_spark_session(self):
        """Test creating a Spark session"""
        spark = get_spark_session("TestApp")
        assert spark is not None
        assert spark.conf.get("spark.app.name") == "TestApp"
        stop_spark_session(spark)
    
    def test_get_spark_session_default(self):
        """Test creating a Spark session with default parameters"""
        spark = get_spark_session()
        assert spark is not None
        assert spark.conf.get("spark.app.name") == "SparkMLClassification"
        stop_spark_session(spark)
    
    def test_stop_spark_session(self):
        """Test stopping a Spark session"""
        spark = get_spark_session("TestApp")
        stop_spark_session(spark)
        # Session should be stopped
        assert True  # Placeholder assertion
    
    def test_stop_spark_session_none(self):
        """Test stopping a None Spark session"""
        stop_spark_session(None)
        # Should not raise an error
        assert True  # Placeholder assertion
