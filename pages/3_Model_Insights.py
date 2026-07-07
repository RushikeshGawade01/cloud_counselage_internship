import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.markdown("<h1>📊 Model Insights</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0a0a0; font-size: 1.1rem; margin-bottom: 2rem;'>Analyzing the performance of various machine learning algorithms evaluated during the research phase.</p>", unsafe_allow_html=True)

# Data for models
models_data = {
    "Model": ["Decision Tree", "Random Forest", "XGBoost", "CatBoost", "LightGBM", "Deep Neural Network"],
    "Accuracy (%)": [97.95, 94.35, 98.98, 99.42, 99.49, 97.03]
}
df_models = pd.DataFrame(models_data)
df_models = df_models.sort_values(by="Accuracy (%)", ascending=False)

st.markdown("<div class='styled-card'>", unsafe_allow_html=True)
st.subheader("Model Accuracy Comparison")

# Plotly Bar Chart
fig = px.bar(
    df_models, 
    x="Model", 
    y="Accuracy (%)",
    color="Accuracy (%)",
    color_continuous_scale="Blues",
    text="Accuracy (%)",
    template="plotly_dark"
)

fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
fig.update_layout(
    xaxis_title="Machine Learning Models",
    yaxis_title="Accuracy (%)",
    yaxis_range=[90, 100],
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)'
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# Why LightGBM?
st.markdown("<h2 style='margin-top: 2rem;'>Why LightGBM was Selected?</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class="styled-card" style="text-align: center; height: 100%;">
            <h3 style="color: #00f0ff;">🏆 Highest Accuracy</h3>
            <p style="color: #d0d0d0; margin-top: 10px;">
                Achieved an industry-leading accuracy of <strong>99.49%</strong>, outperforming all other tree-based and neural network models evaluated.
            </p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="styled-card" style="text-align: center; height: 100%;">
            <h3 style="color: #00ff88;">⚡ Fast Inference</h3>
            <p style="color: #d0d0d0; margin-top: 10px;">
                LightGBM uses histogram-based algorithms that speed up training and inference, making it incredibly responsive for real-time web deployment.
            </p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="styled-card" style="text-align: center; height: 100%;">
            <h3 style="color: #ffaa00;">📊 Best for Tabular Data</h3>
            <p style="color: #d0d0d0; margin-top: 10px;">
                Unlike deep learning, LightGBM excels at handling structured tabular datasets with a mix of categorical and numerical variables natively.
            </p>
        </div>
    """, unsafe_allow_html=True)
