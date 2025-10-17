# 🌸 Iris Classifier

A simple machine learning project that classifies Iris flowers into **Setosa, Versicolor, or Virginica** using a Random Forest model.  
This repo provides two ways to run the project:
- **Web App** (Flask + HTML)
- **GUI App** (Tkinter)

---

## 📂 Project Structure

IRIS PROJECT/
├── gui-app/
│ └── iris_gui.py
│
├── training-model/
│ └── index.py
│
├── web-app/
│ ├── app.py
│ └── templates/
│ └── index.html
│
├── README.md
└── requirements.txt


## ⚙️ Installation
Clone the repository and install dependencies:

```bash
git clone https://github.com/<your-username>/iris-classifier.git
cd iris-classifier

python -m venv venv

# Activate venv
# Windows (PowerShell):
venv\Scripts\Activate.ps1

# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt


## 🚀 Usage
Run the Web App
   -cd web-app
   -python app.py

Run the GUI App
   -cd gui-app
   -python iris_gui.py