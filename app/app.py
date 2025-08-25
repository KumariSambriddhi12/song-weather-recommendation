import streamlit as st
import psycopg2
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('../.env')

# Page configuration
st.set_page_config(
    page_title="Syncloud",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern design
st.markdown("""
<style>
    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #87ceeb 0%, #00bfff 100%);
        font-family: 'Arial', sans-serif;
    }
    
    /* Main content area */
    .main-content {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    }
    
    /* Title styling */
    .main-title {
        font-size: 3.5rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        color: white;
    }
    
    /* Weather cards */
    .weather-card {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
        border: none;
    }
    
    /* Song cards */
    .song-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 1.2rem;
        border-radius: 12px;
        margin: 0.8rem 0;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #fd79a8;
        transition: transform 0.2s ease;
    }
    
    .song-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #fd79a8 0%, #e84393 100%);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        border-radius: 25px;
        font-weight: bold;
        font-size: 1.1rem;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
    }
    
    /* Sliders */
    .stSlider {
        margin: 1.5rem 0;
    }
    
    /* Select boxes */
    .stSelectbox {
        margin: 1rem 0;
    }
    
    /* Text input */
    .stTextInput {
        margin: 1rem 0;
    }
    
    /* Progress spinner */
    .stSpinner {
        color: #fd79a8;
    }
    
    /* Success message */
    .stSuccess {
        background: linear-gradient(135deg, #00b894 0%, #00a382 100%);
        color: white;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Error message */
    .stError {
        background: linear-gradient(135deg, #ff7675 0%, #d63031 100%);
        color: white;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Info boxes */
    .info-box {
        background: linear-gradient(135deg, #fdcb6e 0%, #f39c12 100%);
        color: white;
        padding: 1.2rem;
        border-radius: 12px;
        margin: 1rem 0;
    }
    
    /* Weather icons */
    .weather-icon {
        font-size: 2rem;
        margin-right: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

def get_db_connection():
    """Create database connection"""
    try:
        conn = psycopg2.connect(
            dbname=os.getenv('DB_NAME', 'musicdb'),
            user=os.getenv('DB_USER', 'sambriddhi'),
            password=os.getenv('DB_PASSWORD', 'password'),
            host=os.getenv('DB_HOST', 'localhost'),
            port=os.getenv('DB_PORT', '5432')
        )
        return conn
    except Exception as e:
        st.error(f"Database connection failed: {e}")
        return None

def get_weather_icon(weather_condition):
    """Get emoji icon for weather condition"""
    icons = {
        'Sunny': '☀️',
        'Rainy': '🌧️',
        'Cloudy': '☁️',
        'Snowy': '❄️',
        'Foggy': '🌫️',
        'Clear': '✨',
        'Overcast': '⛅'
    }
    return icons.get(weather_condition, '🌤️')

def get_mood_icon(mood):
    """Get emoji icon for mood"""
    icons = {
        'happy': '😊',
        'calm': '😌',
        'chill': '😎',
        'cosy': '🛋️',
        'neutral': '😐'
    }
    return icons.get(mood, '🎵')

def main():
    """Main application function"""
    
    # Header section
    st.markdown('<h1 class="main-title">🌤️ SynCloud </h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Discover the perfect soundtrack for every weather moment</p>', unsafe_allow_html=True)
    
    # Main content container
    with st.container():
        st.markdown('<div class="main-content">', unsafe_allow_html=True)
        
        # Sidebar
        with st.sidebar:
            st.markdown("### 🎛️ Control Panel")
            st.markdown("---")
            
            # Weather selection
            weather_condition = st.selectbox(
                "**Select Weather Condition**",
                ("Sunny", "Rainy", "Cloudy", "Snowy", "Foggy", "Clear", "Overcast"),
                index=0,
                help="Choose the current weather condition"
            )
            
            # Number of songs
            num_recommendations = st.slider(
                "**Number of Songs**",
                min_value=5,
                max_value=20,
                value=10,
                help="How many song recommendations would you like?"
            )
            
            # City input
            city = st.text_input(
                "**Enter Your City**",
                "Kathmandu",
                help="Enter your city name for a personalized experience"
            )
            
            st.markdown("---")
            
            # Recommendation button
            if st.button(
                "🎵 Get Music Recommendations",
                type="primary",
                use_container_width=True,
                help="Click to generate your weather-based playlist"
            ):
                st.session_state.get_recommendations = True
            else:
                if 'get_recommendations' not in st.session_state:
                    st.session_state.get_recommendations = False
        
        # Main content area
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown("### 🎧 Your Personal Playlist")
            
            if st.session_state.get_recommendations:
                with st.spinner(f"✨ Creating your perfect {weather_condition.lower()} playlist..."):
                    try:
                        conn = get_db_connection()
                        if conn:
                            cur = conn.cursor()
                            
                            # Get mood for weather condition
                            cur.execute(
                                "SELECT suggested_mood FROM weather_mood WHERE weather_condition = %s;", 
                                (weather_condition,)
                            )
                            mood_result = cur.fetchone()
                            
                            if mood_result:
                                suggested_mood = mood_result[0]
                                
                                # Display weather information
                                weather_icon = get_weather_icon(weather_condition)
                                mood_icon = get_mood_icon(suggested_mood)
                                
                                st.markdown(f"""
                                <div class="weather-card">
                                    <h3>{weather_icon} Weather in {city}</h3>
                                    <p><b>Condition:</b> {weather_condition}</p>
                                    <p><b>Recommended Vibe:</b> {suggested_mood.capitalize()} {mood_icon}</p>
                                    <p><b>Perfect for:</b> {['relaxing', 'dancing', 'chilling', 'working', 'dreaming'][hash(city) % 5]} to</p>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # Get song recommendations
                                cur.execute(
                                    """
                                    SELECT track_name, artists, danceability, energy, valence, acousticness 
                                    FROM songs 
                                    WHERE mood = %s 
                                    ORDER BY RANDOM() 
                                    LIMIT %s;
                                    """,
                                    (suggested_mood, num_recommendations)
                                )
                                
                                songs = cur.fetchall()
                                
                                if songs:
                                    for i, (track, artist, dance, energy, valence, acousticness) in enumerate(songs, 1):
                                        # Create a visual rating system
                                        dance_stars = "⭐" * int(dance * 5)
                                        energy_stars = "⚡" * int(energy * 5)
                                        mood_stars = "😊" * int(valence * 5)
                                        
                                        st.markdown(f"""
                                        <div class="song-card">
                                            <h4>#{i} {track}</h4>
                                            <p><b>🎤 Artist:</b> {artist}</p>
                                            <div style="margin: 0.5rem 0;">
                                                <p><b>💃 Danceability:</b> {dance_stars} ({dance:.2f})</p>
                                                <p><b>⚡ Energy:</b> {energy_stars} ({energy:.2f})</p>
                                                <p><b>😊 Mood:</b> {mood_stars} ({valence:.2f})</p>
                                                <p><b>🎸 Acoustic:</b> {"Yes" if acousticness > 0.5 else "No"} ({acousticness:.2f})</p>
                                            </div>
                                        </div>
                                        """, unsafe_allow_html=True)
                                    
                                    st.success(f"🎉 Successfully found {len(songs)} perfect songs for {weather_condition.lower()} weather!")
                                else:
                                    st.warning("No songs found for this mood. Try a different weather condition!")
                                
                                cur.close()
                                conn.close()
                            else:
                                st.warning("We don't have recommendations for this weather type yet. Try 'Sunny' or 'Rainy'!")
                        else:
                            st.error("Could not connect to the database. Please make sure PostgreSQL is running.")
                            
                    except Exception as e:
                        st.error(f"❌ Oops! Something went wrong: {str(e)}")
                        st.info("💡 Make sure you've run the ETL pipeline and the database is properly set up.")
            
            else:
                # Welcome message when no recommendations yet
                st.markdown("""
                <div style="text-align: center; padding: 3rem; color: #666;">
                    <h3>🎵 Welcome to WeatherTunes!</h3>
                    <p>Select a weather condition and click "Get Music Recommendations" to start</p>
                    <p>Discover the perfect soundtrack for any weather moment</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("### 📖 How It Works")
            
            st.markdown("""
            <div class="info-box">
                <h4>🎯 3 Simple Steps:</h4>
                <p>1. <b>Choose weather</b> ☀️🌧️</p>
                <p>2. <b>Enter your city</b> 🏙️</p>
                <p>3. <b>Get perfect music</b> 🎵</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("### 🌦️ Weather Guide")
            st.markdown("""
            - ☀️ **Sunny**: Happy, energetic dance tracks
            - 🌧️ **Rainy**: Calm, acoustic coffee shop vibes  
            - ☁️ **Cloudy**: Chill, relaxing background music
            - ❄️ **Snowy**: Cozy, warm fireplace songs
            - 🌫️ **Foggy**: Mysterious, ambient soundscapes
            - ✨ **Clear**: Bright, uplifting melodies
            - ⛅ **Overcast**: Mellow, thoughtful tunes
            """)
            
            st.markdown("### 💡 Pro Tips")
            st.markdown("""
            - 🎚️ Use the slider to get more songs
            - 🔄 Try different weather conditions
            - 🏙️ Different cities = different vibes
            - 💾 Recommendations refresh each time
            """)
        
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()