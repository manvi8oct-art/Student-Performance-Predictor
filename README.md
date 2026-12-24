# Student Performance Predictor

A beginner-friendly Machine Learning project that predicts student performance categories using study hours, attendance percentage, and previous grades.

LIVE LINK- 
https://student-performance-predictor-lz11.onrender.com/

## About the Project

The Student Performance Predictor uses a **Decision Tree Classifier** to predict whether a student's performance is likely to be:

- Low
- Good
- Excellent

The project combines Machine Learning with Flask and a simple web interface to create a working prediction application.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML
- CSS
- JavaScript
- Joblib

## Project Structure

```text
Student-Performance-Predictor/
│
├── data/
│   └── student_data.csv
│
├── models/
│   └── student_performance_predictor.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── main.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Features

- Dataset loading and exploration using Pandas.
- Data cleaning and preprocessing.
- Training and testing data separation.
- Decision Tree classification model.
- Model evaluation using accuracy, confusion matrix, and classification report.
- Saving and loading the trained model using Joblib.
- Flask API for predictions.
- Frontend integration using JavaScript Fetch API.
- Input validation and error handling.
- Loading state and styled user interface.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Student-Performance-Predictor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
./venv/Scripts/Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Train the Model

```bash
python main.py
```

This trains the model and saves it in the `models/` directory.

### 6. Run the Flask Application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

Enter the required details and click **Predict Performance** to get a prediction.

## How It Works

1. The dataset is loaded using Pandas.
2. Data is prepared for machine learning.
3. The dataset is divided into training and testing sets.
4. A Decision Tree Classifier is trained.
5. The trained model is evaluated and saved.
6. Flask loads the saved model and provides a prediction API.
7. The frontend sends user inputs to the backend.
8. The predicted performance category is displayed on the webpage.

## Learning Outcomes

Through this project, I explored:

- Fundamentals of Machine Learning.
- Data preprocessing using Pandas and NumPy.
- Supervised learning and classification.
- Model training and evaluation.
- Building REST APIs using Flask.
- Connecting frontend and backend.
- Integrating a trained ML model into a web application.

## Limitations

This project uses a small educational dataset for learning purposes. Its predictions are not scientifically validated and should not be used to assess real students or make academic decisions.

## Future Improvements

- Use a larger and more representative dataset.
- Explore additional machine learning algorithms.
- Improve model evaluation.
- Enhance frontend design and user experience.

---

**Built as a beginner Machine Learning project to explore the complete workflow from data preparation to a working web application.**
