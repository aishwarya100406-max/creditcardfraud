# How to Run Credit Card Fraud Detection Project

## Quick Start Guide

### Step 1: Open Terminal
Navigate to the project directory in your terminal/command prompt.

### Step 2: Activate Virtual Environment (Optional)
If you're using a virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies (First Time Only)
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python fraud_app.py
```

### Step 5: Access the Application
The browser will automatically open, or manually visit:
- **Web Interface:** http://127.0.0.1:5000
- **API Endpoint:** http://127.0.0.1:5000/api/predict
- **Health Check:** http://127.0.0.1:5000/api/health

### Step 6: Stop the Application
Press `CTRL+C` in the terminal when you're done.

---

## What You'll See

When you run the application, you'll see:
```
Loading fraud detection model...
✓ Model loaded successfully!

============================================================
Registered Routes:
  {'GET', 'OPTIONS', 'HEAD'} /
  {'GET', 'OPTIONS', 'HEAD'} /api/health
  {'POST', 'OPTIONS'} /api/predict
  {'POST', 'OPTIONS'} /api/batch_predict
  {'GET', 'OPTIONS', 'HEAD'} /static/<path:filename>
============================================================

============================================================
🚀 FRAUD DETECTION SYSTEM
============================================================

📊 Web Interface: http://127.0.0.1:5000
📡 API Endpoint:  http://127.0.0.1:5000/api/predict

✨ Opening browser in 2 seconds...
============================================================
```

---

## Using the Web Interface

1. **Single Transaction Analysis:**
   - Enter transaction amount and time
   - Click "Analyze Transaction"
   - View fraud probability and risk level

2. **Test with Real Fraud Examples:**
   - Click "Load Real Fraud Case" button
   - See actual fraud patterns detected

3. **Batch Processing:**
   - Switch to "Batch Analysis" tab
   - Upload CSV file with multiple transactions
   - View aggregated results

---

## Troubleshooting

### Model Not Found Error
If you see "Error loading model", make sure the trained model exists:
```bash
python src/train.py
```

### Port Already in Use
If port 5000 is busy, the app will show an error. Stop other applications using port 5000 or modify the port in `fraud_app.py`.

### Dependencies Missing
Install all required packages:
```bash
pip install -r requirements.txt
```

---

## Alternative Run Methods

### Run API Only (No Web Interface)
```bash
python api/app.py
```

### Run Standalone Version
```bash
python app_standalone.py
```

### Run Web App (Alternative)
```bash
python web_app.py
```

---

## Next Time You Open the Project

Simply run:
```bash
python fraud_app.py
```

That's it! The application will start and open in your browser automatically.
