import psycopg2
import os
from dotenv import load_dotenv
import logging

# Load environment variables from .env file
load_dotenv('../.env')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('../etl_pipeline.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def get_db_connection():
    """
    Establishes and returns a connection to the PostgreSQL database
    using environment variables.
    """
    try:
        conn = psycopg2.connect(
            dbname=os.getenv('DB_NAME', 'musicdb'),
            user=os.getenv('DB_USER', 'sambriddhi'),
            password=os.getenv('DB_PASSWORD', 'password'),
            host=os.getenv('DB_HOST', 'localhost'),
            port=os.getenv('DB_PORT', '5432')
        )
        logger.info("Database connection established successfully.")
        return conn
    except Exception as e:
        logger.error(f"Error connecting to the database: {e}")
        raise e

def get_jdbc_properties():
    """
    Returns JDBC connection properties for PySpark
    """
    return {
        "user": os.getenv('DB_USER', 'sambriddhi'),
        "password": os.getenv('DB_PASSWORD', 'password'),
        "driver": "org.postgresql.Driver",
        "url": f"jdbc:postgresql://{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}/{os.getenv('DB_NAME', 'musicdb')}"
    }
