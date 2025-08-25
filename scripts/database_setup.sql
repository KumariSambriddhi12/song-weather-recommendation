\c postgres;

-- Drop the database if it exists and recreate it
DROP DATABASE IF EXISTS musicdb;
CREATE DATABASE musicdb;

\c musicdb;

-- Table to store cleaned Spotify songs with a mood
CREATE TABLE IF NOT EXISTS songs (
    track_id VARCHAR(200) PRIMARY KEY,
    track_name VARCHAR(500),
    artists VARCHAR(500),
    danceability FLOAT,
    energy FLOAT,
    valence FLOAT,
    tempo FLOAT,
    acousticness FLOAT,
    mood VARCHAR(50)
);

-- Table to store the weather-mood mapping rules
CREATE TABLE IF NOT EXISTS weather_mood (
    weather_condition VARCHAR(100) PRIMARY KEY,
    suggested_mood VARCHAR(100)
);

-- Insert the predefined weather-to-mood rules
INSERT INTO weather_mood (weather_condition, suggested_mood)
VALUES
    ('Sunny', 'happy'),
    ('Clear', 'happy'),
    ('Rainy', 'calm'),
    ('Rain', 'calm'),
    ('Cloudy', 'chill'),
    ('Clouds', 'chill'),
    ('Snowy', 'cosy'),
    ('Snow', 'cosy'),
    ('Fog', 'chill'),
    ('Mist', 'chill'),
    ('Foggy', 'chill'),
    ('Overcast', 'chill')
ON CONFLICT (weather_condition) DO NOTHING;

-- Create an index on mood for faster queries
CREATE INDEX IF NOT EXISTS idx_songs_mood ON songs(mood);
