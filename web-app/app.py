from flask import Flask, render_template, request
import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Load and train model
iris = load_iris()
X = iris.data
y = iris.target
model = RandomForestClassifier()
model.fit(X, y)

# Create Flask app
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form values
        sepal_length = float(request.form['sepal_length'])
        sepal_width = float(request.form['sepal_width'])
        petal_length = float(request.form['petal_length'])
        petal_width = float(request.form['petal_width'])

        # Predict
        sample = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
        prediction = model.predict(sample)
        species = iris.target_names[prediction[0]]

        return render_template('index.html', result=species.capitalize())
    except:
        return render_template('index.html', result="Invalid input.")

if __name__ == '__main__':
    app.run(debug=True)