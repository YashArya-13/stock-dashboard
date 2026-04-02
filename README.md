# 📊 Stock Market Dashboard (JarNox Assignment)

## 🚀 Overview

This project is a Stock Market Dashboard built using Flask, yfinance, and Chart.js.
It provides real-time stock insights, data processing, and interactive visualization.

---

## ⚙️ Features

* 📈 Fetch real-time stock data using yfinance
* 📊 Calculate Daily Return and 7-Day Moving Average
* 🔗 REST APIs for stock data
* 🖥️ Interactive dashboard using Chart.js
* 📌 Sidebar for selecting different companies
* 💡 Clean and user-friendly UI

---

## 🧠 Data Processing

* Daily Return:
  (Close - Open) / Open

* 7-Day Moving Average:
  Rolling mean of closing prices

---

## 🔗 API Endpoints

### 1. Get Companies

GET /companies

### 2. Get Stock Data

GET /data/{symbol}

### 3. Summary (optional)

GET /summary/{symbol}

---

## 🖥️ Tech Stack

* Backend: Flask (Python)
* Data Source: yfinance
* Frontend: HTML, Bootstrap, Chart.js
* Language: Python, JavaScript

---

## ▶️ How to Run

1. Clone the repository

2. Create virtual environment:
   python -m venv venv

3. Activate:
   venv\Scripts\activate

4. Install dependencies:
   pip install -r requirements.txt

5. Run:
   python app.py

6. Open:
   http://127.0.0.1:5000/

---

## 📸 Output

Dashboard shows:

* Latest Price
* Daily Return
* Moving Average
* Interactive Chart

---

## ✨ Improvements

* Stock comparison feature
* Better UI enhancements
* Deployment (Render / Railway)

---

## 👨‍💻 Author

Yash Arya
