from etl_pipeline.utility import get_jdbc_properties
import logging

logger = logging.getLogger(__name__)

def load_data_to_postgres(df, table_name, mode="overwrite"):
    """
    Loads a PySpark DataFrame into PostgreSQL
    """
    logger.info(f"Loading data into PostgreSQL table: {table_name}")
    
    db_properties = get_jdbc_properties()
    
    try:
        df.write \
            .format("jdbc") \
            .option("url", db_properties["url"]) \
            .option("dbtable", table_name) \
            .option("user", db_properties["user"]) \
            .option("password", db_properties["password"]) \
            .option("driver", db_properties["driver"]) \
            .mode(mode) \
            .save()
        
        logger.info(f"Successfully loaded {df.count()} records into {table_name}")
        
    except Exception as e:
        logger.error(f"Failed to load data into {table_name}: {e}")
        raise e
