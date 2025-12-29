import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import LabelEncoder

# Set page configuration
st.set_page_config(
    page_title="Fuel Consumption Predictor",
    page_icon="🚗",
    layout="wide"
)

# Title and description
st.title("🚗 Vehicle Fuel Consumption Predictor")
st.markdown("""
This app predicts the fuel consumption of vehicles based on their specifications.
Enter the vehicle details below to get an instant prediction!
""")

# Load the saved model and scaler
@st.cache_resource
def load_model():
    try:
        with open('best_fuel_consumption_model.pkl', 'rb') as file:
            model = pickle.load(file)
        with open('scaler.pkl', 'rb') as file:
            scaler = pickle.load(file)
        return model, scaler
    except FileNotFoundError:
        st.error("Model files not found! Please ensure 'best_fuel_consumption_model.pkl' and 'scaler.pkl' are in the same directory.")
        return None, None

model, scaler = load_model()

# Load dataset to get unique values for dropdowns
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('/Users/hasiniaddanki/Downloads/FuelConsumption.csv')
        return df
    except FileNotFoundError:
        st.error("Dataset not found! Please ensure 'FuelConsumption.csv' is available.")
        return None

df = load_data()

if df is not None and model is not None:
    # Create two columns for input
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Vehicle Specifications")
        
        # Get unique values for categorical inputs
        makes = sorted(df['MAKE'].unique())
        vehicle_classes = sorted(df['VEHICLECLASS'].unique())
        transmissions = sorted(df['TRANSMISSION'].unique())
        fuel_types = sorted(df['FUELTYPE'].unique())
        
        make = st.selectbox("Make (Brand)", makes)
        
        # Filter models based on selected make
        models_for_make = sorted(df[df['MAKE'] == make]['MODEL'].unique())
        model_name = st.selectbox("Model", models_for_make)
        
        vehicle_class = st.selectbox("Vehicle Class", vehicle_classes)
        
        model_year = st.number_input(
            "Model Year", 
            min_value=int(df['MODELYEAR'].min()), 
            max_value=int(df['MODELYEAR'].max()) + 5,
            value=int(df['MODELYEAR'].max())
        )
    
    with col2:
        st.subheader("Engine & Fuel Details")
        
        engine_size = st.slider(
            "Engine Size (L)", 
            min_value=float(df['ENGINESIZE'].min()), 
            max_value=float(df['ENGINESIZE'].max()),
            value=float(df['ENGINESIZE'].median()),
            step=0.1
        )
        
        cylinders = st.selectbox(
            "Number of Cylinders",
            sorted(df['CYLINDERS'].unique())
        )
        
        transmission = st.selectbox("Transmission Type", transmissions)
        fuel_type = st.selectbox("Fuel Type", fuel_types)
        
        # Additional features
        fuel_city = st.slider(
            "City Fuel Consumption (L/100km)",
            min_value=float(df['FUELCONSUMPTION_CITY'].min()),
            max_value=float(df['FUELCONSUMPTION_CITY'].max()),
            value=float(df['FUELCONSUMPTION_CITY'].median()),
            step=0.1
        )
        
        fuel_hwy = st.slider(
            "Highway Fuel Consumption (L/100km)",
            min_value=float(df['FUELCONSUMPTION_HWY'].min()),
            max_value=float(df['FUELCONSUMPTION_HWY'].max()),
            value=float(df['FUELCONSUMPTION_HWY'].median()),
            step=0.1
        )
        
        fuel_comb_mpg = st.slider(
            "Combined Fuel Consumption (mpg)",
            min_value=float(df['FUELCONSUMPTION_COMB_MPG'].min()),
            max_value=float(df['FUELCONSUMPTION_COMB_MPG'].max()),
            value=float(df['FUELCONSUMPTION_COMB_MPG'].median()),
            step=1.0
        )
        
        co2_emissions = st.slider(
            "CO2 Emissions (g/km)",
            min_value=float(df['CO2EMISSIONS'].min()),
            max_value=float(df['CO2EMISSIONS'].max()),
            value=float(df['CO2EMISSIONS'].median()),
            step=1.0
        )
    
    # Prediction button
    st.markdown("---")
    if st.button("🔮 Predict Fuel Consumption", type="primary", use_container_width=True):
        # Prepare the input data
        # Create a dataframe with the input
        input_data = pd.DataFrame({
            'MODELYEAR': [model_year],
            'MAKE': [make],
            'MODEL': [model_name],
            'VEHICLECLASS': [vehicle_class],
            'ENGINESIZE': [engine_size],
            'CYLINDERS': [cylinders],
            'TRANSMISSION': [transmission],
            'FUELTYPE': [fuel_type],
            'FUELCONSUMPTION_CITY': [fuel_city],
            'FUELCONSUMPTION_HWY': [fuel_hwy],
            'FUELCONSUMPTION_COMB_MPG': [fuel_comb_mpg],
            'CO2EMISSIONS': [co2_emissions]
        })
        
        # Encode categorical variables
        categorical_cols = ['MAKE', 'MODEL', 'VEHICLECLASS', 'TRANSMISSION', 'FUELTYPE']
        
        for col in categorical_cols:
            le = LabelEncoder()
            # Fit on all possible values from dataset
            le.fit(df[col].astype(str))
            input_data[col + '_encoded'] = le.transform(input_data[col].astype(str))
        
        # Prepare features in the correct order
        numerical_cols = ['MODELYEAR', 'ENGINESIZE', 'CYLINDERS', 
                         'FUELCONSUMPTION_CITY', 'FUELCONSUMPTION_HWY', 
                         'FUELCONSUMPTION_COMB_MPG', 'CO2EMISSIONS']
        encoded_cols = [col + '_encoded' for col in categorical_cols]
        feature_cols = numerical_cols + encoded_cols
        
        X_input = input_data[feature_cols]
        
        # Scale the features
        X_scaled = scaler.transform(X_input)
        
        # Make prediction
        prediction = model.predict(X_scaled)[0]
        
        # Display results
        st.success("### Prediction Complete!")
        
        result_col1, result_col2, result_col3 = st.columns(3)
        
        with result_col1:
            st.metric(
                label="Predicted Combined Fuel Consumption",
                value=f"{prediction:.2f} L/100km"
            )
        
        with result_col2:
            # Convert to mpg for reference (US gallon)
            mpg_value = 235.214 / prediction  # Conversion factor
            st.metric(
                label="Equivalent MPG (US)",
                value=f"{mpg_value:.1f} mpg"
            )
        
        with result_col3:
            # Fuel efficiency rating
            if prediction < 7:
                rating = "⭐⭐⭐⭐⭐ Excellent"
                color = "green"
            elif prediction < 9:
                rating = "⭐⭐⭐⭐ Good"
                color = "lightgreen"
            elif prediction < 11:
                rating = "⭐⭐⭐ Average"
                color = "orange"
            elif prediction < 13:
                rating = "⭐⭐ Below Average"
                color = "darkorange"
            else:
                rating = "⭐ Poor"
                color = "red"
            
            st.metric(label="Fuel Efficiency Rating", value=rating)
        
        # Additional information
        st.info(f"""
        **Vehicle Summary:**
        - **{model_year} {make} {model_name}**
        - Engine: {engine_size}L, {cylinders} cylinders
        - Transmission: {transmission}
        - Fuel Type: {fuel_type}
        - Predicted Combined Fuel Consumption: **{prediction:.2f} L/100km**
        """)
        
        # Show comparison with average
        avg_consumption = df['FUELCONSUMPTION_COMB'].mean()
        difference = prediction - avg_consumption
        
        if difference < 0:
            st.success(f"✅ This vehicle is **{abs(difference):.2f} L/100km** more efficient than the average vehicle in the dataset!")
        else:
            st.warning(f"⚠️ This vehicle consumes **{difference:.2f} L/100km** more than the average vehicle in the dataset.")

    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This app uses a **Machine Learning model** to predict vehicle fuel consumption.
        
        ### How it works:
        1. Enter vehicle specifications
        2. Click "Predict"
        3. Get instant fuel consumption prediction
        
        ### Model Information:
        - **Algorithm**: Linear Regression
        - **Accuracy**: 99.99%
        - **Features**: 12 input features
        
        ### Tips:
        - More cylinders = higher consumption
        - Larger engines = higher consumption
        - Highway driving is more efficient
        - Diesel vehicles are generally more efficient
        """)
        
        st.markdown("---")
        st.markdown("**Created by:** ML Student Project")
        st.markdown("**Date:** December 2025")
else:
    st.error("⚠️ Unable to load model or dataset. Please check the file paths.")
