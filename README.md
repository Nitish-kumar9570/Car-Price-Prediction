# 🚘 Car Price Prediction using Machine Learning

A Machine Learning project that predicts the selling price of used cars based on different car-related features such as present price, fuel type, transmission type, kilometers driven, owner count, and car age.

This project was built using Python, Scikit-learn, Pandas, and Streamlit with a clean and interactive web interface.

---

# 📌 Project Overview

The main goal of this project is to understand the complete Machine Learning workflow from:

- Data Collection
- Data Preprocessing
- Feature Engineering
- Model Training
- Model Evaluation
- Prediction System
- Web App Deployment

The model is trained on historical car data and predicts the estimated resale value of a car.

---

# ✨ Features

- Clean and interactive UI
- Real-time car price prediction
- Machine Learning based prediction system
- Professional Streamlit web application
- Feature importance analysis
- Random Forest Regression model
- Responsive layout

---

# 🛠 Technologies Used

## Programming Language
- Python

## Libraries
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pickle

---

# 📂 Project Structure

```text
Car-Price-Prediction/
│
├── car_price_prediction.ipynb
├── car data.csv
├── app.py
├── requirements.txt
├── README.md
└── car_price_model.pkl
```

---

# 📊 Dataset Features

| Feature | Description |
|---|---|
| Present_Price | Current ex-showroom price |
| Driven_kms | Total kilometers driven |
| Fuel_Type | Petrol / Diesel / CNG |
| Selling_type | Dealer or Individual |
| Transmission | Manual or Automatic |
| Owner | Previous owner count |
| Car_Age | Age of the car |

---

# 🤖 Machine Learning Model

## Model Used
- Random Forest Regressor

The Random Forest model was used because it provides better prediction accuracy for nonlinear datasets and handles feature relationships effectively.

---

# 📈 Model Workflow

1. Load Dataset
2. Data Cleaning
3. Feature Engineering
4. Label Encoding
5. Train-Test Split
6. Model Training
7. Model Evaluation
8. Save Model using Pickle
9. Deploy with Streamlit

---

# 📉 Evaluation Metrics

The model was evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

---

# 🚀 How to Run the Project

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/Car-Price-Prediction.git
```

---

## 2️⃣ Open Project Folder

```bash
cd Car-Price-Prediction
```

---

## 3️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Run Jupyter Notebook

```bash
jupyter notebook
```

Open:

```text
car_price_prediction.ipynb
```

Run all cells to train the model and generate:

```text
car_price_model.pkl
```

---

## 5️⃣ Run Streamlit App

```bash
streamlit run app.py
```

---

# 💻 Streamlit Web Application

The Streamlit application allows users to:

- Enter car details
- Select fuel type
- Select transmission type
- Predict car resale value instantly

The UI is designed with a modern and professional layout for better user experience.

---

# 🌍 Real-World Applications

This type of system can be used in:

- Used car selling platforms
- Automobile valuation systems
- Insurance companies
- Car dealership analytics
- Vehicle resale platforms

---

# 🔮 Future Improvements

- Hyperparameter tuning
- More advanced ML models
- Deep Learning integration
- Cloud deployment
- Live market data integration
- User authentication system

---

# 👨‍💻 Author

## Nitish Kumar

BCA Student | Machine Learning Enthusiast | Data Science Learner

---

# ⭐ Conclusion

This project helped in understanding:

- End-to-end Machine Learning workflow
- Regression algorithms
- Data preprocessing
- Model deployment
- Streamlit application development

It is a beginner-to-intermediate level Machine Learning project suitable for:

- College Projects
- Resume Building
- GitHub Portfolio
- Internship Applications
