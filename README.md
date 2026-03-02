# Credit Card Fraud Detection

Machine learning system to detect fraudulent credit card transactions in real-time.

## Project Structure
- `data/` - Dataset storage
- `notebooks/` - EDA and experimentation
- `src/` - Source code
- `models/` - Trained models
- `api/` - Flask API for deployment
- `templates/` - Web interface HTML
- `static/` - CSS and JavaScript files

## Setup
```bash
pip install -r requirements.txt
```

## How to Run the Project

### Step 1: Open Terminal
Open your terminal or command prompt in the project directory.

### Step 2: Activate Virtual Environment (if using one)
```bash
# On Windows
venv\Scripts\activate

# On Mac/Linux
source venv/bin/activate
```

### Step 3: Run the Application
```bash
python fraud_app.py
```

### Step 4: Access the Web Interface
The application will automatically open in your browser at:
- Web Interface: http://127.0.0.1:5000
- API Endpoint: http://127.0.0.1:5000/api/predict
- Health Check: http://127.0.0.1:5000/api/health

### Step 5: Stop the Application
Press `CTRL+C` in the terminal to stop the server.

## Features
- Real-time fraud detection with ML model
- Interactive web interface
- Test with real fraud examples
- Batch processing support
- REST API for integration

## Dataset
Use Kaggle Credit Card Fraud Detection dataset or similar imbalanced transaction data.
