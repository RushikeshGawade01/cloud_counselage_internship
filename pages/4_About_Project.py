import streamlit as st

st.markdown("<h1>ℹ️ About the Project</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0; font-size: 1.1rem; margin-bottom: 2rem;'>The journey from 8.17% to 99.49% accuracy through data-centric AI approaches.</p>", unsafe_allow_html=True)

st.markdown("<div class='styled-card'>", unsafe_allow_html=True)
st.subheader("The Problem Statement")
st.markdown("""
    <p style="color: #d0d0d0; line-height: 1.6;">
        Choosing the right career is one of the most critical decisions for a student. Traditional career counseling 
        is often subjective and not scalable. The goal of this project was to build an AI-based Career Prediction System 
        that can map a student's academic, technical, and behavioral attributes to the most suitable tech career with high precision.
    </p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="styled-card" style="height: 100%;">
            <h3 style="color: #ff0055;">⚠️ Initial Dataset Observation</h3>
            <p style="color: #d0d0d0; line-height: 1.6; margin-top: 10px;">
                During the initial analysis phase, it was observed that the relationship between input features and target career labels was relatively weak.
                <br><br>
                As a result, machine learning models struggled to identify strong predictive patterns from the dataset.
            </p>
            <div style="background: rgba(255, 0, 85, 0.1); padding: 15px; border-radius: 10px; margin-top: 15px; border-left: 4px solid #ff0055;">
                <strong>Initial Random Forest Accuracy: 8.17%</strong>
            </div>
            <p style="color: #a0a0a0; font-size: 0.9rem; margin-top: 10px;">
                This indicated that the dataset required additional refinement to improve feature-label consistency and enhance model learnability.
            </p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="styled-card" style="height: 100%;">
            <h3 style="color: #00ff88;">🛠️ The Solution: Label Engineering</h3>
            <p style="color: #d0d0d0; line-height: 1.6; margin-top: 10px;">
                Instead of tuning hyperparameters endlessly, we took a <strong>data-centric approach</strong>. 
                We implemented <em>Label Engineering</em> to re-annotate the dataset logically. 
                Rules were defined based on the 19 features to properly assign the 12 career classes.
            </p>
            <div style="background: rgba(0, 255, 136, 0.1); padding: 15px; border-radius: 10px; margin-top: 15px; border-left: 4px solid #00ff88;">
                <strong>Improved Final Accuracy: 99.49%</strong>
            </div>
            <p style="color: #a0a0a0; font-size: 0.9rem; margin-top: 10px;">
                With logically consistent data, models learned the underlying patterns almost perfectly.
            </p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<h2 style='margin-top: 2rem;'>Key Takeaway</h2>", unsafe_allow_html=True)
st.markdown("""
    <div class="styled-card" style="border: 1px solid #00f0ff; background: rgba(0, 240, 255, 0.05);">
        <p style="font-size: 1.2rem; text-align: center; color: #e0e0e0; margin: 0; padding: 20px;">
            <span style="font-size: 2rem; display: block; margin-bottom: 10px;">💡</span>
            <strong>Data Quality > Model Complexity.</strong> <br>
            Original dataset labels were inconsistent. After improving the label quality through programmatic logical mapping, 
            the model performance improved drastically from 8% to over 99%.
        </p>
    </div>
""", unsafe_allow_html=True)
