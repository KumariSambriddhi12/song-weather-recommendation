from pyspark.sql import SparkSession
import logging

logger = logging.getLogger(__name__)

def extract_data(spark, file_path, data_type="spotify"):
    """
    Extracts data from CSV files with proper error handling
    """
    logger.info(f"Extracting {data_type} data from: {file_path}")
    
    try:
        df = spark.read \
            .option("header", "true") \
            .option("inferSchema", "true") \
            .option("multiLine", "true") \
            .option("quote", "\"") \
            .option("escape", "\"") \
            .csv(file_path)
        
        logger.info(f"Successfully extracted {data_type} data. Schema: {df.schema}")
        logger.info(f"Number of {data_type} records: {df.count()}")
        
        return df
        
    except Exception as e:
        logger.error(f"Failed to extract {data_type} data from {file_path}: {e}")
        raise e
