# Car Price Prediction Website

A machine learning-powered web application that predicts the price of used cars based on various features like company, model, year, kilometers driven, and fuel type.

## Features

- 🚗 Predict used car prices instantly
- 📊 Trained on real car sales data
- 🎨 Clean and responsive web interface
- ⚡ Fast predictions using Linear Regression
- 🛡️ Handles unknown car models gracefully

## Tech Stack

- **Backend:** Flask (Python)
- **Machine Learning:** scikit-learn, pandas, numpy
- **Frontend:** HTML, CSS
- **Model:** Linear Regression with pandas get_dummies encoding

## How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/atharv8757/car-price-prediction-website.git
   cd car-price-prediction-website
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

## Screenshot

![Car Price Prediction Website](static/ml-working.png)

## Project Structure

```
car-price-prediction-website/
├── app.py                 # Flask application
├── model.pkl              # Trained ML model
├── columns.pkl            # Feature columns for prediction
├── cleaned_data.csv       # Dataset for dropdown options
├── requirements.txt       # Python dependencies
├── static/                # Static files (CSS, images)
└── templates/             # HTML templates
    ├── home.html
    ├── about.html
    ├── car-project.html
    └── car-project-result.html
```

## Author

**Atharv**

---

⭐ If you found this project helpful, please give it a star!
