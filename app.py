from flask import Flask , jsonify, request, render_template
import joblib

app = Flask(__name__)

model = joblib.load("models/student_performance_predictor.pkl")
@app.route('/')

def home():
    return render_template('index.html')

@app.route('/predict',methods=['POST'])
def predict():
    data = request.get_json()

    if not data:
        return jsonify({'error: No input data provided'}),400
    study_hours = data.get('study_hours')
    attendance_percentage = data.get('attendance_percentage')
    previous_grades = data.get('previous_grades')

    if study_hours is None or attendance_percentage is None or previous_grades is None:
        return jsonify({'error': 'All fields are required'}), 400
    
    try:
        study_hours = float(study_hours)
        attendance_percentage = float(attendance_percentage)
        previous_grades = float(previous_grades)
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid input. Please enter numeric values.'}), 400
    if(study_hours < 0 or attendance_percentage < 0 or previous_grades < 0):
        return jsonify({'error': 'Values must be non-negative'}), 400
    if not (0 <= attendance_percentage <= 100):
        return jsonify({'error': 'Attendance percentage must be between 0 and 100'}), 400
    if not (0 <= previous_grades <= 100):
        return jsonify({'error': 'Previous grades must be between 0 and 100'}), 400
    if not (0 <= study_hours <= 24):
        return jsonify({'error': 'Study hours must be between 0 and 24'}), 400
    
    input_data = [[study_hours, attendance_percentage, previous_grades]]

    prediction = model.predict(input_data)

    return jsonify({'prediction': prediction[0]})
if __name__ == '__main__':
    app.run(debug=True)
