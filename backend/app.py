from flask import Flask, request, jsonify
import pickle
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = pickle.load(open('../model/salary_model.pkl','rb'))

# Home route
@app.route('/')
def home():
    return "Salary Prediction API is running!"
@app.route('/predict', methods=['POST','GET'])
def predict():

    if request.method == "GET":
        return "Use POST request to get prediction"

    data = request.json

    experience = data['experience']
    education = data['education']
    skills = data['skills']

    prediction = model.predict([[experience, education, skills]])

    return jsonify({
        "predicted_salary": int(prediction[0])
    })

@app.route('/favicon.ico')
def favicon():
    return "", 204

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)