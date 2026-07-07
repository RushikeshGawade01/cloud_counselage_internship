import streamlit as st

# Must be the first Streamlit command
st.set_page_config(
    page_title="AI Career Prediction",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.style import inject_custom_css

# Inject custom CSS for modern UI
inject_custom_css()

# Define pages
home_page = st.Page("pages/1_Home.py", title="Home", icon="🏠", default=True)
prediction_page = st.Page("pages/2_Career_Prediction.py", title="Career Prediction", icon="🎯")
insights_page = st.Page("pages/3_Model_Insights.py", title="Model Insights", icon="📊")
about_page = st.Page("pages/4_About_Project.py", title="About Project", icon="ℹ️")

# Set up navigation
pg = st.navigation({
    "Application": [home_page, prediction_page],
    "Information": [insights_page, about_page]
})

# Run the navigation
pg.run()
