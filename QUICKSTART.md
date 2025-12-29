# 🚀 Quick Start Guide - Streamlit App

## Running the App

1. **Open Terminal** in the project folder:
   ```bash
   cd /Users/hasiniaddanki/Desktop/fuel
   ```

2. **Activate Virtual Environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Run Streamlit:**
   ```bash
   streamlit run app.py
   ```

4. **Open Browser:**
   - The app will automatically open at `http://localhost:8501`
   - Or manually visit: http://localhost:8501

## Using the App

### Step 1: Enter Vehicle Specifications (Left Column)
- **Make**: Select brand (Toyota, Honda, Ford, etc.)
- **Model**: Choose specific model (updates based on make)
- **Vehicle Class**: Type of vehicle (SUV, Sedan, Pickup, etc.)
- **Model Year**: Year of manufacture

### Step 2: Engine & Fuel Details (Right Column)
- **Engine Size**: In liters (e.g., 2.0L, 3.5L)
- **Cylinders**: Number of engine cylinders (4, 6, 8, etc.)
- **Transmission**: Type (Automatic, Manual, CVT, etc.)
- **Fuel Type**: Gasoline, Diesel, Premium, etc.

### Step 3: Performance Metrics
- **City Fuel Consumption**: L/100km in city driving
- **Highway Fuel Consumption**: L/100km on highways
- **Combined MPG**: Miles per gallon (combined)
- **CO2 Emissions**: Grams per kilometer

### Step 4: Get Prediction
1. Click the **"🔮 Predict Fuel Consumption"** button
2. View results:
   - **Predicted Consumption**: Main prediction in L/100km
   - **Equivalent MPG**: US miles per gallon
   - **Efficiency Rating**: Star rating (⭐⭐⭐⭐⭐)
   - **Vehicle Summary**: Complete overview
   - **Comparison**: How it compares to average

## Tips for Best Results

### 🎯 Realistic Input Values
- Use actual vehicle specifications
- City consumption is typically higher than highway
- Larger engines generally consume more fuel
- More cylinders = higher consumption

### 🔍 Understanding Ratings
- **⭐⭐⭐⭐⭐ Excellent**: < 7 L/100km
- **⭐⭐⭐⭐ Good**: 7-9 L/100km
- **⭐⭐⭐ Average**: 9-11 L/100km
- **⭐⭐ Below Average**: 11-13 L/100km
- **⭐ Poor**: > 13 L/100km

### 💡 Quick Conversions
- **L/100km to MPG**: Lower L/100km = Better efficiency
- **1 L/100km ≈ 235 MPG**
- **10 L/100km ≈ 23.5 MPG**

## Features Overview

### 📊 Model Information
- **Algorithm**: Linear Regression
- **Accuracy**: 99.99%
- **Training Data**: 1067 vehicles
- **Features Used**: 12 input parameters

### 🎨 Interface Features
- **Interactive Sliders**: Easy value adjustment
- **Dynamic Dropdowns**: Filtered by selections
- **Real-time Validation**: Ensures valid inputs
- **Responsive Design**: Works on all screen sizes
- **Visual Feedback**: Color-coded results

## Troubleshooting

### App Won't Start
```bash
# Check Python environment
which python

# Reinstall dependencies
pip install -r requirements.txt

# Try different port
streamlit run app.py --server.port 8502
```

### Model Not Found Error
- Ensure `best_fuel_consumption_model.pkl` is in the same folder
- Ensure `scaler.pkl` is in the same folder
- Run the Jupyter notebook first to generate models

### Dataset Not Found
- Update path in `app.py` line 38
- Or copy `FuelConsumption.csv` to project folder

### Port Already in Use
```bash
# Kill existing Streamlit process
pkill -f streamlit

# Or use different port
streamlit run app.py --server.port 8502
```

## Keyboard Shortcuts

- **⌘ + R** (Mac) / **Ctrl + R** (Windows): Refresh app
- **⌘ + K** (Mac) / **Ctrl + K** (Windows): Clear cache
- **Ctrl + C** in terminal: Stop the app

## Stopping the App

1. Go to the terminal where Streamlit is running
2. Press **Ctrl + C**
3. Terminal will show: "Stopping..."
4. App will shut down

## Next Steps

### Customize the App
- Edit `app.py` to add features
- Change colors, layout, or styling
- Add more visualization options

### Deploy Online
- Use Streamlit Cloud (free)
- Deploy to Heroku
- Share with others via URL

### Enhance Features
- Add batch prediction
- Export results to CSV
- Compare multiple vehicles
- Add more visualizations

## Example Workflow

1. **Start App**: `streamlit run app.py`
2. **Select Vehicle**: 2023 Toyota Camry
3. **Set Engine**: 2.5L, 4 cylinders, Automatic
4. **Adjust Values**: City: 8.5, Highway: 6.5
5. **Click Predict**: Get instant results!

## Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **Scikit-learn**: https://scikit-learn.org
- **Pandas Guide**: https://pandas.pydata.org

---

**Need Help?** Check the main README.md or your course materials!

**Happy Predicting! 🚗💨**
