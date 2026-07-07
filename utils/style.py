import streamlit as st

def inject_custom_css():
    st.markdown("""
        <style>
        /* Main background */
        .stApp {
            background-color: #0e1117;
            color: #e0e0e0;
        }
        
        /* Styled cards for metrics and content */
        .styled-card {
            background: rgba(30, 33, 48, 0.7);
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 20px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.05);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .styled-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 40px 0 rgba(0, 240, 255, 0.2);
            border: 1px solid rgba(0, 240, 255, 0.3);
        }
        
        /* Headings */
        h1, h2, h3 {
            color: #ffffff;
            font-family: 'Inter', 'Roboto', sans-serif;
            font-weight: 600;
            letter-spacing: -0.5px;
        }
        
        h1 {
            background: -webkit-linear-gradient(45deg, #00f0ff, #0055ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 1rem;
        }
        
        /* Prediction Result Text */
        .prediction-result {
            font-size: 2.5rem;
            font-weight: bold;
            text-align: center;
            margin: 20px 0;
            background: -webkit-linear-gradient(45deg, #00ff88, #00f0ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        /* Progress bar styling */
        .stProgress > div > div > div > div {
            background-image: linear-gradient(to right, #00f0ff, #00ff88);
        }
        
        /* Button styling */
        .stButton>button {
            border-radius: 8px;
            background: linear-gradient(45deg, #0055ff, #00f0ff);
            color: white;
            font-weight: 600;
            border: none;
            padding: 10px 24px;
            transition: all 0.3s ease;
        }
        
        .stButton>button:hover {
            transform: scale(1.05);
            box-shadow: 0 0 15px rgba(0, 240, 255, 0.5);
        }
        </style>
    """, unsafe_allow_html=True)
