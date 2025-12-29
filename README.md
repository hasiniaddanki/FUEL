# 🚗 Fuel Consumption Prediction Project

A machine learning project that predicts vehicle fuel consumption based on specifications, with an interactive Streamlit web app!

## 📁 Project Structure

```
fuel/
├── fuel consuption.ipynb          # Main Jupyter notebook with ML pipeline
├── app.py                          # Streamlit web application
├── best_fuel_consumption_model.pkl # Trained ML model
├── scaler.pkl                      # Feature scaler
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## 🎯 Features

- **Machine Learning Model**: Predicts fuel consumption with 99.99% accuracy
- **5 ML Algorithms Compared**: Linear Regression, Decision Tree, SVR, Random Forest, Gradient Boosting
- **Interactive Web App**: User-friendly Streamlit interface
- **Real-time Predictions**: Instant fuel consumption estimates
- **Efficiency Rating**: Visual rating system for fuel efficiency

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Dataset: `FuelConsumption.csv` (path: `/Users/hasiniaddanki/Downloads/FuelConsumption.csv`)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /Users/hasiniaddanki/Desktop/fuel
   ```

2. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies (if not already installed):**
   ```bash
   pip install -r requirements.txt
   ```

## 📊 Using the Jupyter Notebook

To explore the ML model development:

```bash
jupyter notebook "fuel consuption.ipynb"
```

The notebook contains:
1. Data Loading
2. Data Preprocessing
3. Feature Engineering
4. Model Training (5 algorithms)
5. Model Evaluation
6. Model Saving

## 🌐 Running the Streamlit App

Launch the web application:

```bash
streamlit run app.py
```

The app will open in your default browser (usually at `http://localhost:8501`)

### Using the App

1. **Select Vehicle Specifications:**
   - Make/Brand (e.g., Toyota, Honda, Ford)
   - Model
   - Year
   - Engine size
   - Number of cylinders
   - Transmission type
   - Fuel type

2. **Adjust Performance Metrics:**
   - City fuel consumption
   - Highway fuel consumption
   - Combined MPG
   - CO2 emissions

3. **Get Prediction:**
   - Click "Predict Fuel Consumption"
   - View predicted consumption in L/100km
   - See equivalent MPG
   - Get fuel efficiency rating

## 🎓 Model Performance

| Model               | Accuracy |
|---------------------|----------|
| Linear Regression   | 99.99%   |
| Gradient Boosting   | 99.93%   |
| Random Forest       | 99.93%   |
| Decision Tree       | 99.79%   |
| SVR                 | 98.15%   |

**Best Model:** Linear Regression (saved as `best_fuel_consumption_model.pkl`)

## 📦 Dependencies

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- streamlit
- plotly

## 🔧 Troubleshooting

### Model files not found
Make sure `best_fuel_consumption_model.pkl` and `scaler.pkl` are in the same directory as `app.py`.

### Dataset not found
Update the dataset path in `app.py` (line 38) to match your FuelConsumption.csv location.

### Port already in use
Run Streamlit on a different port:
```bash
streamlit run app.py --server.port 8502
```

## 📝 Project Workflow

1. **Data Collection**: Load FuelConsumption.csv dataset
2. **Data Preprocessing**: 
   - Encode categorical variables
   - Scale numerical features
   - Split into train/test sets
3. **Model Training**: Train 5 different ML algorithms
4. **Model Evaluation**: Compare accuracy scores
5. **Model Deployment**: Save best model and create Streamlit app

## 🎨 Streamlit App Features

- **Interactive Inputs**: Dropdowns, sliders, and number inputs
- **Real-time Predictions**: Instant results on button click
- **Visual Feedback**: Color-coded efficiency ratings
- **Comparison Metrics**: Compare with dataset average
- **Responsive Design**: Works on desktop and mobile

## 👨‍🎓 Student Project

This project was created as a machine learning assignment to demonstrate:
- End-to-end ML pipeline development
- Model comparison and selection
- Web application deployment
- User-friendly interface design

## 📄 License

This is an educational project created for learning purposes.

## 🤝 Contributing

Feel free to fork this project and make improvements!

## 📧 Contact

For questions or feedback about this project, please reach out through your academic institution.

---

**Happy Predicting! 🚗💨**
