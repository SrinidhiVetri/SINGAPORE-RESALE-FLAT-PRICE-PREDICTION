import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import pickle

# Load model and columns
#model = pickle.load(open("resale_model.pkl", "rb"))
#model_columns = pickle.load(open("model_columns.pkl", "rb"))

@st.cache_resource
def load_model():
    model = pickle.load(open("resale_model.pkl", "rb"))
    columns = pickle.load(open("model_columns.pkl", "rb"))
    return model, columns

model, model_columns = load_model()

# Page config
st.set_page_config(
    page_title="Singapore Flat Price Prediction",
    layout="centered"
)

# Title
st.title("🏠 Singapore Resale Flat Price Prediction")


with st.sidebar:
    
    select=option_menu("Main Menu",["HOME","PREDICTION","ABOUT"])

if select =="HOME":
    st.subheader("Welcome to the Singapore Resale Flat Price Prediction App!")
    st.write("""
        This app allows you to estimate the resale price of HDB flats in Singapore based on various features such as floor area, lease commencement year, storey range, town, flat type, and flat model.
        
        To get started, simply navigate to the "PREDICTION" tab and input the required details about your flat. Once you click the "Predict Price" button, you'll receive an estimated resale price based on our trained machine learning model.
        
        Feel free to explore different combinations of features to see how they affect the predicted price. If you have any questions or feedback, please don't hesitate to reach out!
    """)
elif select =="PREDICTION":
    st.write("Enter flat details below to predict resale price")
# Inputs
    floor_area_sqm = st.number_input(
        "Floor Area (sqm)",
        min_value=20.0,
        max_value=300.0,
        value=90.0
    )

    lease_commence_date = st.number_input(
        "Lease Commence Year",
        min_value=1960,
        max_value=2026,
        value=2000
    )

    flat_age = 2026 - lease_commence_date

    storey_range = st.selectbox(
        "Storey Range",
        [
            "01 TO 03", "04 TO 06", "07 TO 09", "10 TO 12",
            "13 TO 15", "16 TO 18", "19 TO 21", "22 TO 24",
            "25 TO 27", "28 TO 30", "31 TO 33", "34 TO 36",
            "37 TO 39", "40 TO 42", "43 TO 45", "46 TO 48"
        ]
    )

    town = st.selectbox(
        "Town",
        [
            "ANG MO KIO", "BEDOK", "BISHAN", "BUKIT BATOK",
            "BUKIT MERAH", "BUKIT PANJANG", "CHOA CHU KANG",
            "CLEMENTI", "GEYLANG", "HOUGANG", "JURONG EAST",
            "JURONG WEST", "KALLANG/WHAMPOA", "PASIR RIS",
            "PUNGGOL", "QUEENSTOWN", "SEMBAWANG", "SENGKANG",
            "SERANGOON", "TAMPINES", "TOA PAYOH",
            "WOODLANDS", "YISHUN"
        ]
    )

    flat_type = st.selectbox(
        "Flat Type",
        ["1 ROOM", "2 ROOM", "3 ROOM", "4 ROOM", "5 ROOM", "EXECUTIVE"]
    )

    flat_model = st.selectbox(
        "Flat Model",
        [
            "Improved",
            "New Generation",
            "Model A",
            "Simplified",
            "Standard",
            "Apartment",
            "Maisonette",
            "Premium Apartment"
        ]
    )

    # Input dictionary
    input_data = {
        "floor_area_sqm": floor_area_sqm,
        "lease_commence_date": lease_commence_date,
        "flat_age": flat_age
    }

    # Convert to dataframe
    input_df = pd.DataFrame([input_data])

    # One-hot encoding manually
    categorical_data = {
        f"storey_range_{storey_range}": 1,
        f"town_{town}": 1,
        f"flat_type_{flat_type}": 1,
        f"flat_model_{flat_model}": 1
    }

    for col, val in categorical_data.items():
        input_df[col] = val

    # Add missing columns
    for col in model_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    # Reorder columns
    input_df = input_df[model_columns]

    # Prediction
    if st.button("Predict Price", type="primary",icon_position="left"):

        prediction = model.predict(input_df)[0]

        st.success(f"Estimated Resale Price: SGD ${prediction:,.2f}")

elif select =="ABOUT":
    st.subheader("About This App")
    st.write("""
        This application was developed to provide an estimate of the resale price of HDB flats in Singapore based on various features. The model was trained using historical resale flat transaction data and incorporates features such as floor area, lease commencement year, storey range, town, flat type, and flat model.
        
        The machine learning model used for prediction is a Random Forest Regressor, which was chosen for its ability to handle complex relationships between features and provide accurate predictions. The model was trained on a dataset of resale flat transactions and validated using cross-validation techniques to ensure its reliability.
        
        Please note that the predicted price is an estimate and may not reflect the actual market value of a flat. It is recommended to use this tool as a reference and consult with real estate professionals for more accurate valuations.
    """)
