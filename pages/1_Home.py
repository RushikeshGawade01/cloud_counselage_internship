import streamlit as st

st.markdown("<h1 style='text-align: center; font-size: 3.5rem;'>🚀 AI Career Prediction System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.5rem; color: #a0a0a0; margin-bottom: 2rem;'>Discover your ideal career path using Advanced Machine Learning</p>", unsafe_allow_html=True)

# Hero Section
st.markdown("""
    <div class="styled-card" style="text-align: center; margin-bottom: 2rem;">
        <h2 style="margin-bottom: 1rem;">Welcome to the Future of Career Guidance</h2>
        <p style="font-size: 1.1rem; line-height: 1.6; color: #d0d0d0;">
            This project predicts the most suitable career for students based on their academic, technical, 
            and behavioral attributes. By analyzing 19 distinct features, our highly optimized LightGBM model 
            can classify individuals into one of 12 targeted tech careers with exceptional accuracy.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<h2 style='margin-top: 2rem; margin-bottom: 1.5rem;'>Key Statistics</h2>", unsafe_allow_html=True)

# Statistics Cards Layout
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div class="styled-card" style="text-align: center;">
            <h3 style="color: #00f0ff; font-size: 2.5rem; margin: 0;">6,901</h3>
            <p style="font-size: 1rem; margin-top: 5px; color: #a0a0a0;">Dataset Size</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="styled-card" style="text-align: center;">
            <h3 style="color: #00ff88; font-size: 2.5rem; margin: 0;">19</h3>
            <p style="font-size: 1rem; margin-top: 5px; color: #a0a0a0;">Features</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="styled-card" style="text-align: center;">
            <h3 style="color: #ffaa00; font-size: 2.5rem; margin: 0;">12</h3>
            <p style="font-size: 1rem; margin-top: 5px; color: #a0a0a0;">Career Classes</p>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class="styled-card" style="text-align: center;">
            <h3 style="color: #ff0055; font-size: 2.5rem; margin: 0;">99.49%</h3>
            <p style="font-size: 1rem; margin-top: 5px; color: #a0a0a0;">Best Accuracy</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<hr style='border: 1px solid rgba(255,255,255,0.1); margin: 3rem 0;'>", unsafe_allow_html=True)

st.markdown("""
    <div style="text-align: center; color: #888;">
        <p>Built with ❤️ using Streamlit & LightGBM</p>
    </div>
""", unsafe_allow_html=True)
