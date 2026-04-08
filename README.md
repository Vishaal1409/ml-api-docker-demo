# 🚀 ML Model Deployment with Flask & Docker

## 📌 Overview

This project demonstrates how to build, serve, and containerize a machine learning model using Flask and Docker.

A simple Decision Tree model is trained to classify whether a number is **odd or even**, and is exposed as a REST API.

---

## 🧠 Tech Stack

* Python
* Flask
* Scikit-learn
* Docker

---

## ⚙️ How It Works

1. Train a model using `model.py`
2. Save the trained model as `model.pkl`
3. Serve predictions using a Flask API (`app.py`)
4. Containerize the application using Docker

---

## 📂 Project Structure

- task1-flask-website → Basic Flask website with HTML templates  
- ml-api → Machine Learning API with Docker deployment

## 🏃‍♂️ Run Locally

### Step 1: Install dependencies

```
pip install -r requirements.txt
```

### Step 2: Train model

```
python model.py
```

### Step 3: Run Flask app

```
python app.py
```

---

## 🐳 Run with Docker

### Build image

```
docker build -t simple-ml .
```

### Run container

```
docker run -p 5000:5000 simple-ml
```

---

## 🔗 API Usage

### Endpoint:

```
POST /predict
```

### Request:

```json
{
  "number": 7
}
```

### Response:

```json
{
  "result": 1
}
```

---

## 📌 Example (PowerShell)

```
irm "http://localhost:5000/predict" -Method Post -Body '{"number":7}' -ContentType "application/json"
```

---

## 🎯 Key Learning Outcomes

* Building a machine learning model
* Creating REST APIs using Flask
* Containerizing applications with Docker
* Running ML models in production-like environments

---

## ⚠️ Note

This project is for demonstration purposes. The model is intentionally simple to focus on deployment concepts.

---

## 👨‍💻 Author

Vishaal
