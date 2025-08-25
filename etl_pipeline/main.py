from pyspark.sql import SparkSession
from etl_pipeline.extract import extract_data
from etl_pipeline.transform import transform_spotify_data
from etl_pipeline.load import load_data_to_postgres
from etl_pipeline.utility import get_db_connection
import logging
import os

logger = logging.getLogger(__name__)

def setup_spark():
    """Configure and return Spark session with PostgreSQL JDBC driver"""
    jar_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../jar/postgresql-42.6.0.jar')
    
    return SparkSession.builder \
        .appName("WeatherSongETL") \
        .config("spark.jars", jar_path) \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .getOrCreate()

def main():
    """Main ETL pipeline execution"""
    logger.info("="*50)
    logger.info("STARTING WEATHER-SONG ETL PIPELINE")
    logger.info("="*50)
    
    spark = None
    try:
        # Initialize Spark
        spark = setup_spark()
        logger.info("Spark session initialized successfully")
        
        # Define paths - using absolute paths for clarity
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        spotify_path = os.path.join(project_root, 'data/raw_spotify_data/spotify_songs.csv')
        
        logger.info(f"Project root: {project_root}")
        logger.info(f"Spotify path: {spotify_path}")
        
        # Check if files exist
        if not os.path.exists(spotify_path):
            logger.error(f"Spotify file not found at: {spotify_path}")
            logger.error("Please ensure the CSV file is in data/raw_spotify_data/")
            return
        
        # ETL Process
        logger.info("Phase 1: Extraction")
        spotify_df = extract_data(spark, spotify_path, "spotify")
        
        logger.info("Phase 2: Transformation")
        transformed_df = transform_spotify_data(spotify_df)
        
        if transformed_df is None:
            logger.error("Transformation failed. Please check your CSV column names.")
            return
        
        logger.info("Sample of transformed data:")
        transformed_df.show(5, truncate=False)
        
        logger.info("Phase 3: Loading")
        load_data_to_postgres(transformed_df, "songs")
        
        logger.info("="*50)
        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY!")
        logger.info("="*50)
        
    except Exception as e:
        logger.error(f"ETL Pipeline failed with error: {e}")
        import traceback
        logger.error(traceback.format_exc())
        
    finally:
        if spark:
            spark.stop()
            logger.info("Spark session stopped")

if __name__ == "__main__":
    main()
