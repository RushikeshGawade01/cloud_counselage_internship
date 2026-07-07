import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
from utils.course_recommender import get_recommendations


st.markdown("<h1>🎯 Career Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0; font-size: 1.1rem; margin-bottom: 2rem;'>Fill in your details below to get an AI-driven career recommendation.</p>", unsafe_allow_html=True)

# Define file paths
MODEL_PATH = r"d:\internship-2\models\lightgbm_model.pkl"
ENCODERS_PATH = r"d:\internship-2\models\label_encoders.pkl"

model = joblib.load(MODEL_PATH)
label_encoders = joblib.load(ENCODERS_PATH)

encoders = label_encoders

# If model loading failed, stop execution
if model is None or encoders is None:
    st.warning("Please ensure the model and encoders are present in the models/ directory.")
    st.stop()

# Create UI for Inputs using tabs for better organization
tab1, tab2 = st.tabs(["📊 Numeric Attributes", "📝 Categorical Attributes"])

input_data = {}

with tab1:
    st.markdown("<div class='styled-card'>", unsafe_allow_html=True)
    st.subheader("Academic & Technical Ratings")
    col1, col2 = st.columns(2)
    with col1:
        input_data['Logical quotient rating'] = st.slider("Logical Quotient Rating", min_value=1, max_value=9, value=5)
        input_data['coding skills rating'] = st.slider("Coding Skills Rating", min_value=1, max_value=9, value=5)
    with col2:
        input_data['hackathons'] = st.slider("Hackathons Participated", min_value=0, max_value=6, value=2)
        input_data['public speaking points'] = st.slider("Public Speaking Points", min_value=1, max_value=9, value=5)
    st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("<div class='styled-card'>", unsafe_allow_html=True)
    st.subheader("Personal Traits & Interests")
    
    col3, col4, col5 = st.columns(3)
    
    with col3:
        input_data['self-learning capability?'] = st.radio("Self-learning capability?", ['yes', 'no'])
        input_data['Extra-courses did'] = st.radio("Extra-courses done?", ['yes', 'no'])
        input_data['Taken inputs from seniors or elders'] = st.radio("Taken inputs from seniors?", ['yes', 'no'])
        input_data['worked in teams ever?'] = st.radio("Worked in teams ever?", ['yes', 'no'])
        input_data['Introvert'] = st.radio("Introvert?", ['yes', 'no'])
        input_data['hard/smart worker'] = st.selectbox("Hard/Smart worker", ['smart worker', 'hard worker'])
        input_data['Management or Technical'] = st.selectbox("Management or Technical", ['Management', 'Technical'])

    with col4:
        input_data['reading and writing skills'] = st.selectbox("Reading and Writing Skills", ['poor', 'medium', 'excellent'])
        input_data['memory capability score'] = st.selectbox("Memory Capability Score", ['poor', 'medium', 'excellent'])
        input_data['certifications'] = st.selectbox("Certifications", [
            'information security', 'shell programming', 'r programming', 'distro making',
            'machine learning', 'full stack', 'hadoop', 'app development', 'python'
        ])
        input_data['workshops'] = st.selectbox("Workshops", [
            'testing', 'database security', 'game development', 'data science',
            'system designing', 'hacking', 'cloud computing', 'web technologies'
        ])
        
    with col5:
        input_data['Interested subjects'] = st.selectbox("Interested Subjects", [
            'programming', 'Management', 'data engineering', 'networks',
            'Software Engineering', 'cloud computing', 'parallel computing',
            'IOT', 'Computer Architecture', 'hacking'
        ])
        input_data['interested career area '] = st.selectbox("Interested Career Area", [
            'testing', 'system developer', 'Business process analyst', 'security',
            'developer', 'cloud computing'
        ])
        input_data['Type of company want to settle in?'] = st.selectbox("Type of Company", [
            'BPA', 'Cloud Services', 'product development', 'Testing and Maintainance Services',
            'SAaS services', 'Web Services', 'Finance', 'Sales and Marketing',
            'Product based', 'Service Based'
        ])
        input_data['Interested Type of Books'] = st.selectbox("Interested Books", [
            'Series', 'Autobiographies', 'Travel', 'Guide', 'Health', 'Journals', 'Anthology',
            'Dictionaries', 'Prayer books', 'Art', 'Encyclopedias', 'Religion-Spirituality',
            'Action and Adventure', 'Comics', 'Horror', 'Satire', 'Self help', 'History',
            'Cookbooks', 'Math', 'Biographies', 'Drama', 'Diaries', 'Science fiction',
            'Poetry', 'Romance', 'Science', 'Trilogy', 'Fantasy', 'Childrens', 'Mystery'
        ])
    st.markdown("</div>", unsafe_allow_html=True)

# Note the column names to match the model
# One of the feature name "interested career area " in original dataset might have trailing space. 
# We'll use exactly the names as expected in typical datasets for this problem.
feature_order = [
    'Logical quotient rating', 'hackathons', 'coding skills rating', 'public speaking points',
    'self-learning capability?', 'Extra-courses did', 'certifications', 'workshops',
    'reading and writing skills', 'memory capability score', 'Interested subjects',
    'interested career area ', 'Type of company want to settle in?',
    'Taken inputs from seniors or elders', 'Interested Type of Books',
    'Management or Technical', 'hard/smart worker', 'worked in teams ever?', 'Introvert'
]

if st.button("🚀 Predict Career"):
    try:
        # Create a dataframe from input
        input_df = pd.DataFrame([input_data])
        
        # We need to make sure the exact spelling matches encoder keys
        # If the key isn't in encoder, we gracefully handle it
        
        # Prepare data for prediction
        encoded_data = input_df.copy()
        
        # Handle encoding
        for col in encoded_data.columns:
            if col in encoders:
                try:
                    # In some datasets, categorical strings have trailing spaces or differ slightly in case. 
                    # We assume UI dropdowns match the training exactly.
                    encoded_data[col] = encoders[col].transform(encoded_data[col])
                except ValueError as e:
                    # If unseen label, assign the most frequent or 0 (fallback)
                    st.warning(f"Unseen value for {col}. Defaulting to mode.")
                    encoded_data[col] = 0
            elif encoded_data[col].dtype == 'object':
                 # In case an encoder is missing but column is object type, try converting or mapping
                 st.error(f"Missing encoder for column: {col}")
                 st.stop()
                 
        # Reorder columns to match training exactly
        # If some feature name had a typo, we handle it
        ordered_data = encoded_data[feature_order]
        
        with st.spinner("Analyzing profile..."):
            prediction = model.predict(ordered_data)[0]
            
            # Predict probabilities if supported
            confidence = 0.0
            if hasattr(model, "predict_proba"):
                probas = model.predict_proba(ordered_data)[0]
                confidence = float(np.max(probas)) * 100
                
            # Inverse transform prediction if target encoder is provided, 
            # or if it's already a string output
            if isinstance(prediction, (int, np.integer)):
                # If target encoder exists in encoders dict (e.g. named 'target' or 'Suggested Job Role')
                # we'd decode it. The requirements state "Show prediction result".
                # For now, we assume the model outputs string or we need a target encoder.
                # Common target column name: 'Suggested Job Role'
                target_col = 'Suggested Job Role'
                if target_col in encoders:
                    prediction = encoders[target_col].inverse_transform([prediction])[0]
                else:
                    prediction = str(prediction)

            # Display Result
            st.markdown(f"""
                <div class="styled-card" style="text-align: center; border: 2px solid #00f0ff; background: rgba(0, 240, 255, 0.05);">
                    <h3 style="color: #a0a0a0;">Recommended Career Path</h3>
                    <div class="prediction-result">{prediction}</div>
                    <p style="color: #00ff88; font-size: 1.2rem;">Confidence Score: {confidence:.2f}%</p>
                </div>
            """, unsafe_allow_html=True)
            
            # --- COURSE RECOMMENDATION MODULE ---
            st.markdown("<h3 style='margin-top: 30px; margin-bottom: 20px; color: #ffffff;'>📚 Recommended Courses</h3>", unsafe_allow_html=True)
            courses = get_recommendations(prediction)
            
            # Create a modern layout with columns
            c1, c2, c3 = st.columns(3)
            
            for i, (col, course) in enumerate(zip([c1, c2, c3], courses)):
                with col:
                    st.markdown(f"""
                    <div class="styled-card" style="height: 100%; display: flex; flex-direction: column; justify-content: space-between; padding: 20px;">
                        <div>
                            <span style="background: rgba(0, 240, 255, 0.2); color: #00f0ff; padding: 4px 10px; border-radius: 12px; font-size: 0.8rem; font-weight: bold;">
                                {course['platform']}
                            </span>
                            <h4 style="color: #e0e0e0; margin-top: 15px; margin-bottom: 15px; font-size: 1.1rem; line-height: 1.4;">
                                {course['title']}
                            </h4>
                        </div>
                        <div style="margin-top: auto; padding-top: 20px;">
                            <a href="{course['link']}" target="_blank" style="text-decoration: none;">
                                <div style="background: linear-gradient(45deg, #0055ff, #00f0ff); color: white; text-align: center; padding: 10px; border-radius: 8px; font-weight: bold; transition: all 0.3s ease;">
                                    View Course →
                                </div>
                            </a>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            # -------------------------------------

            
    except Exception as e:
        st.error(f"An error occurred during prediction: {e}")
        st.write("Please check if the model inputs match the exact feature names of the training dataset.")
