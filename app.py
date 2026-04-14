from flask import Flask, render_template, request

app = Flask(__name__)

# Sample disease database 
disease_data = {
    "diabetes": {
        "description": "A chronic condition that affects blood sugar levels.",
        "symptoms": "Increased thirst, frequent urination, fatigue",
        "treatment": "Insulin therapy, diet control, exercise"
    },
    "malaria": {
        "description": "A mosquito-borne infectious disease.",
        "symptoms": "Fever, chills, sweating",
        "treatment": "Antimalarial medications"
    },
    "covid-19": {
        "description": "Respiratory illness caused by coronavirus.",
        "symptoms": "Fever, cough, difficulty breathing",
        "treatment": "Supportive care, oxygen therapy"
    }
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    disease = request.form['disease'].lower()

    if disease in disease_data:
        result = disease_data[disease]
    else:
        result = {"description": "Not found", "symptoms": "-", "treatment": "-"}

    return render_template('result.html', disease=disease, data=result)

if __name__ == '__main__':
    app.run(debug=True)