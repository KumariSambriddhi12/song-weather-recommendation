from pyspark.sql import functions as F
from pyspark.sql.types import StringType
import logging

logger = logging.getLogger(__name__)

def categorize_song_mood(danceability, energy, valence, acousticness):
    """
    Categorize song mood based on audio features using rule-based approach
    """
    try:
        danceability = float(danceability) if danceability else 0.5
        energy = float(energy) if energy else 0.5
        valence = float(valence) if valence else 0.5
        acousticness = float(acousticness) if acousticness else 0.5
        
        if danceability > 0.7 and energy > 0.7 and valence > 0.7:
            return "happy"
        elif energy < 0.4 and acousticness > 0.6:
            return "calm"
        elif valence > 0.6 and danceability > 0.5:
            return "chill"
        elif acousticness > 0.5 and energy < 0.5:
            return "cosy"
        else:
            return "neutral"
    except:
        return "neutral"

# Register UDF
mood_udf = F.udf(categorize_song_mood, StringType())

def transform_spotify_data(df):
    """
    Transform Spotify data: clean, select columns, and assign moods
    """
    logger.info("Starting Spotify data transformation...")
    
    # Select and rename columns (based on your CSV structure)
    transformed_df = df.select(
        F.col("track_id").alias("track_id"),
        F.col("track_name").alias("track_name"),
        F.col("artists").alias("artists"),
        F.col("danceability").alias("danceability"),
        F.col("energy").alias("energy"),
        F.col("valence").alias("valence"),
        F.col("acousticness").alias("acousticness"),
        F.col("tempo").alias("tempo")
    )
    
    # Clean data
    transformed_df = transformed_df.dropDuplicates(["track_id"]).dropna(subset=['track_id'])
    
    # Add mood classification
    transformed_df = transformed_df.withColumn('mood', mood_udf('danceability', 'energy', 'valence', 'acousticness'))
    
    logger.info("Spotify data transformation completed successfully")
    return transformed_df
