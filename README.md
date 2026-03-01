# 🫀 Heart Disease Prediction System (CardioGuard AI)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine_Learning-orange?style=for-the-badge&logo=scikit-learn)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-success?style=for-the-badge)
![Pandas & Numpy](https://img.shields.io/badge/Data_Processing-Pandas_&_Numpy-red?style=for-the-badge)

## 📌 Project Overview
The **Heart Disease Prediction System** is a machine learning-based diagnostic tool designed to evaluate the risk of cardiovascular disease. By analyzing 13 critical clinical parameters, this system provides a highly accurate prediction of whether a patient is at risk of heart disease or is healthy. 

This project includes comprehensive **Exploratory Data Analysis (EDA)**, robust feature scaling, and a modern, user-friendly desktop application built for medical professionals.

## 🚀 Key Features
* **Exploratory Data Analysis (EDA):** In-depth visualizations using Seaborn and Matplotlib (Violin plots, Heatmaps, Bar charts) to understand feature correlations.
* **Optimized Machine Learning Model:** Utilizes a carefully trained **Decision Tree Classifier** (compared against KNN and Linear models) for highly accurate predictions.
* **Data Standardization:** Implemented `StandardScaler` to ensure zero data leakage and unbiased feature evaluation.
* **Enterprise-Grade GUI:** A premium, dark-themed clinical dashboard built with `CustomTkinter` for real-time patient data entry and instant risk analysis.

## 📊 Clinical Features Analyzed (13 Parameters)
The model takes the following inputs to generate predictions:
1. **Age** (in years)
2. **Sex** (1 = Male, 0 = Female)
3. **Chest Pain Type** (Values 0-3)
4. **Resting Blood Pressure** (mm Hg)
5. **Serum Cholesterol** (mg/dl)
6. **Fasting Blood Sugar** (> 120 mg/dl, 1 = True; 0 = False)
7. **Resting ECG Results** (Values 0-2)
8. **Maximum Heart Rate Achieved**
9. **Exercise Induced Angina** (1 = Yes; 0 = No)
10. **ST Depression (Oldpeak)** induced by exercise
11. **Slope of the peak exercise ST segment** (Values 0-2)
12. **Number of Major Vessels** (0-3) colored by fluoroscopy
13. **Thalassemia** (0 = Normal; 1 = Fixed defect; 2 = Reversable defect)

## 📸 System Interface
*(✏️ Note for Jawad: Apne GUI ka screenshot yahan drag-and-drop karein)*

## ⚙️ Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/your-username/Heart-Disease-Prediction-System.git
cd Heart-Disease-Prediction-System
```
**2. Install dependencies**
Make sure you have Python installed. Then run:
```bash
pip install pandas numpy scikit-learn matplotlib seaborn customtkinter joblib
```
**3. Generate the Model (Optional but Recommended)**
Run the Jupyter Notebook `Heart_Disease_prediction.ipynb` locally to explore the data and generate the `heart_model.pkl` and `heart_scaler.pkl` files.

**4. Run the Clinical Dashboard**
Once the `.pkl` files are in your directory, start the app:
```bash
python heart_app.py
```

## 🧠 Project Architecture
- **Data Preprocessing:** Handled missing values, outliers, and applied StandardScaler.
- **Model Training:** Split data (80% Train, 20% Test) and trained the Decision Tree Classifier.
- **Serialization:** Saved the trained model and scaler using joblib for persistent memory.
- **Deployment:** Loaded the serialized files into a Python-based interactive GUI for end-user interaction.

## 👨‍💻 Developed By
Muhammad Jawad  
Machine Learning Engineer & Software Developer  
LinkedIn: https://www.linkedin.com/in/muhammad-jawad-92380629a/