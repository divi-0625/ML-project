import tkinter as tk
from tkinter import messagebox
import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Load the data and train the model
iris = load_iris()
X = iris.data
y = iris.target
model = RandomForestClassifier()
model.fit(X, y)

# GUI setup
def predict_species():
    try:
        # Get inputs
        sepal_length = float(entry1.get())
        sepal_width = float(entry2.get())
        petal_length = float(entry3.get())
        petal_width = float(entry4.get())

        # Create input sample
        sample = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
        prediction = model.predict(sample)
        flower = iris.target_names[prediction[0]]

        # Show result
        messagebox.showinfo("Prediction", f"Predicted Species: {flower.capitalize()}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Create window
window = tk.Tk()
window.title("Iris Flower Classifier")

# Labels and Entry Fields
labels = ["Sepal Length", "Sepal Width", "Petal Length", "Petal Width"]
entries = []

for i, label_text in enumerate(labels):
    tk.Label(window, text=label_text).grid(row=i, column=0, padx=10, pady=5)
    entry = tk.Entry(window)
    entry.grid(row=i, column=1, padx=10, pady=5)
    entries.append(entry)

entry1, entry2, entry3, entry4 = entries

# Predict Button
tk.Button(window, text="Predict", command=predict_species).grid(row=4, column=0, columnspan=2, pady=10)

# Start the GUI
window.mainloop()