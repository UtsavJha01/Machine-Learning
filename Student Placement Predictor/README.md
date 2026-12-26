# Student Placement Predictor

A Streamlit application that estimates whether a student is likely to be placed based on academic, skills, and placement-preparation details. It uses a trained Gaussian Naive Bayes classifier and displays the predicted outcome with its confidence.

## Project files

- `app.py` — Streamlit user interface and prediction logic.
- `model.ipynb` — notebook used to explore the data, train and evaluate models, and save the selected model artifacts.
- `placementdata.csv` — student placement dataset used for model training.
- `Naive_Bayes.pkl` — trained Gaussian Naive Bayes classifier.
- `scaler.pkl` — fitted feature scaler used before prediction.
- `columns.pkl` — expected feature names and order for model input.

Keep the three `.pkl` files in the same directory as `app.py`; the app loads them relative to its own location.

## Requirements

- Python
- Streamlit
- pandas
- joblib
- scikit-learn

Install the Python packages with:

```powershell
python -m pip install streamlit pandas joblib scikit-learn
```

## Run the app

From the project directory, run:

```powershell
python -m streamlit run app.py
```

Streamlit will print a local URL to open in your browser. Enter the student's details and select **Predict placement** to see the predicted outcome and confidence.

## Prediction inputs

The form collects:

- CGPA
- Number of internships, projects, and workshops/certifications
- Aptitude test score and soft skills rating
- Extracurricular activity participation
- Placement training completion
- SSC and HSC marks

The app encodes **No** as `0` and **Yes** as `1` for the two yes/no fields, arranges the input in the feature order saved in `columns.pkl`, and scales it with `scaler.pkl` before calling the model. The model classes are `0` (not placed) and `1` (placed).