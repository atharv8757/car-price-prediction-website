"""
Flask app for car price prediction
Uses pandas get_dummies() - safe for unknown categories
"""

from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load model and columns
model = pickle.load(open('model.pkl', 'rb'))
columns = pickle.load(open('columns.pkl', 'rb'))

# Load data for dropdown options
df = pd.read_csv('cleaned_data.csv')


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/car-project')
def car_project():
    companies = sorted(df['company'].unique())
    names = sorted(df['name'].unique())
    fuel_types = sorted(df['fuel_type'].unique())
    return render_template('car-project.html', 
                           companies=companies, 
                           names=names, 
                           fuel_types=fuel_types)


@app.route('/car-project-result')
def car_project_result():
    # Get user inputs
    company = request.args.get('company')
    name = request.args.get('name')
    year = int(request.args.get('year'))
    kms_driven = int(request.args.get('kms_driven'))
    fuel_type = request.args.get('fuel_type')

    # Create input dataframe
    input_data = pd.DataFrame({
        'name': [name],
        'company': [company],
        'year': [year],
        'kms_driven': [kms_driven],
        'fuel_type': [fuel_type]
    })

    # Apply get_dummies (same as training)
    input_encoded = pd.get_dummies(input_data, columns=['name', 'company', 'fuel_type'])

    # Align columns with training columns
    # Missing columns get filled with 0 (unknown categories become zero vectors)
    input_final = pd.DataFrame(columns=columns)
    for col in input_encoded.columns:
        if col in columns:
            input_final[col] = input_encoded[col].values
    input_final = input_final.fillna(0)

    # Make prediction
    result = round(model.predict(input_final)[0], 2)

    return render_template('car-project-result.html',
                           company=company,
                           name=name,
                           year=year,
                           kms_driven=kms_driven,
                           fuel_type=fuel_type,
                           result=result)


if __name__ == '__main__':
    app.run(debug=True)
