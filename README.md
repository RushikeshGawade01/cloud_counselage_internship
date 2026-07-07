# AI Career Prediction 🎯

An AI-based Career Prediction System built with Streamlit that maps a student's academic, technical, and behavioral attributes to the most suitable tech career with high precision.

## 🚀 The Data-Centric Journey
Choosing the right career is critical, but traditional counseling isn't always scalable or data-driven. This project solves that by utilizing a Machine Learning approach to predict the best fit out of 12 tech career classes based on 19 user features.

**From 8.17% to 99.49% Accuracy**
- **The Problem:** The initial dataset had weak relationships between input features and target labels, resulting in a poor baseline accuracy of **8.17%** using a Random Forest model.
- **The Solution:** Instead of endless hyperparameter tuning, we adopted a **Data-Centric AI** approach. We applied *Label Engineering* to logically re-annotate the dataset based on feature rules.
- **The Result:** After improving the data quality, the LightGBM model achieved an outstanding **99.49%** accuracy, proving that **Data Quality > Model Complexity**.

## 🛠️ Tech Stack
- **Frontend / UI:** [Streamlit](https://streamlit.io/)
- **Machine Learning:** LightGBM, Scikit-Learn
- **Data Manipulation:** Pandas, NumPy
- **Visualizations:** Plotly, Matplotlib
- **Language:** Python

## 🌟 Features
1. **Home (`1_Home.py`)**: An elegant introduction and overview of the application.
2. **Career Prediction (`2_Career_Prediction.py`)**: An interactive form where users enter their academic and behavioral attributes. The LightGBM model predicts the ideal tech career and the system recommends relevant courses to upskill in that area.
3. **Model Insights (`3_Model_Insights.py`)**: Dive into data visualizations to understand feature importances and how the model makes decisions.
4. **About Project (`4_About_Project.py`)**: Learn about the data-centric engineering journey that drastically improved the model's accuracy.

## 📂 Project Structure
```text
├── app.py                   # Main Streamlit application entry point
├── requirements.txt         # Python dependencies
├── .streamlit/              # Streamlit configuration settings
├── data/                    
│   └── PS2_Dataset_improved.csv # Engineered dataset used for training
├── models/
│   ├── lightgbm_model.pkl   # Pre-trained LightGBM classification model
│   └── label_encoders.pkl   # Encoders for categorical features
├── pages/                   # Multi-page application structure
│   ├── 1_Home.py
│   ├── 2_Career_Prediction.py
│   ├── 3_Model_Insights.py
│   └── 4_About_Project.py
└── utils/                   # Helper functions and utilities
    ├── course_recommender.py# Logic for recommending courses based on prediction
    └── style.py             # Custom CSS injection for modern UI
```

## 💻 How to Run Locally

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```

2. **Install the dependencies**:
   Make sure you have Python installed. Then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

4. Open your browser and go to `http://localhost:8501` to view the app!

## 💡 Key Takeaway
Original dataset labels can sometimes be inconsistent. By programmatically improving label quality through logical mapping, model performance can be drastically enhanced without needing overly complex architectures.
