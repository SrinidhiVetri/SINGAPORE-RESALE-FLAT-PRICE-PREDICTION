🏠 SINGAPORE RESALE FLAT PRICE PREDICTION
========================================

📌 PROJECT OVERVIEW
This is a Machine Learning Streamlit web application that predicts the resale price of Singapore flats based on user inputs like town, flat type, floor area, storey range, and lease information.

The trained regression model estimates property prices in SGD ($).

----------------------------------------

🚀 FEATURES
- Predict resale flat price instantly
- Simple Streamlit user interface
- Handles categorical and numerical inputs
- One-hot encoding for model compatibility
- Real-time prediction with result display 🎉

----------------------------------------

🧠 MACHINE LEARNING WORKFLOW
1. Data preprocessing
2. Feature engineering
   - Flat age calculation
   - Encoding categorical variables
3. Model training (Regression model)
4. Model saved using Pickle
5. Deployment using Streamlit

----------------------------------------

📊 INPUT FEATURES

Numerical Features:
- Floor Area (sqm)
- Lease Commence Year
- Flat Age (auto calculated)

Categorical Features:
- Storey Range
- Town
- Flat Type
- Flat Model

----------------------------------------

🛠 TECH STACK
- Python
- Streamlit
- Pandas
- Scikit-learn
- Pickle

----------------------------------------

📁 PROJECT STRUCTURE

Singapore-Resale-Price-Prediction/
│
├── app.py
├── resale_model.pkl
├── model_columns.pkl
├── README.txt

----------------------------------------

▶️ HOW TO RUN

1. Install dependencies:
   pip install streamlit pandas scikit-learn

2. Run the app:
   streamlit run app.py

----------------------------------------

🎯 HOW IT WORKS
- User enters flat details
- Data is preprocessed and encoded
- ML model predicts resale price
- Output displayed in SGD ($)

----------------------------------------

💡 SAMPLE OUTPUT
Estimated Resale Price: SGD $520,450.75

----------------------------------------

⚙️ MODEL DETAILS
- Regression Machine Learning Model
- One-hot encoded categorical variables
- Trained on Singapore housing dataset

----------------------------------------

👨‍💻 AUTHOR
Machine Learning / Data Science Project using Streamlit

----------------------------------------

📜 LICENSE
For educational purposes only