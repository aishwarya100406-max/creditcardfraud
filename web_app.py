from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
from datetime import datetime
import webbrowser
from threading import Timer

app = Flask(__name__)

# Load trained model
print("Loading fraud detection model...")
model = joblib.load('models/fraud_detector.pkl')
print("✓ Model loaded successfully!")

@app.route('/')
def home():
    """Serve the main web interface"""
    return render_template('index.html')

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy', 
        'model': 'loaded',
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict fraud for a single transaction"""
    try:
        data = request.get_json()
        df = pd.DataFrame([data])
        
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0]
        
        result = {
            'fraud': bool(prediction),
            'fraud_probability': float(probability[1]),
            'normal_probability': float(probability[0]),
            'risk_level': 'HIGH' if probability[1] > 0.7 else 'MEDIUM' if probability[1] > 0.3 else 'LOW',
            'timestamp': datetime.utcnow().isoformat() + 'Z'
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/batch_predict', methods=['POST'])
def batch_predict():
    """Predict fraud for multiple transactions"""
    try:
        data = request.get_json()
        transactions = data['transactions']
        df = pd.DataFrame(transactions)
        
        predictions = model.predict(df)
        probabilities = model.predict_proba(df)
        
        results = []
        for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
            results.append({
                'transaction_id': i,
                'fraud': bool(pred),
                'fraud_probability': float(prob[1]),
                'risk_level': 'HIGH' if prob[1] > 0.7 else 'MEDIUM' if prob[1] > 0.3 else 'LOW'
            })
        
        return jsonify({'predictions': results, 'total': len(results)})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

def open_browser():
    """Open browser after a short delay"""
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 FRAUD DETECTION SYSTEM")
    print("="*60)
    print("\n📊 Web Interface: http://127.0.0.1:5000")
    print("📡 API Endpoint:  http://127.0.0.1:5000/api/predict")
    print("\n✨ Opening browser in 2 seconds...")
    print("="*60 + "\n")
    
    # Open browser after 2 seconds
    Timer(2, open_browser).start()
    
    app.run(debug=False, host='0.0.0.0', port=5000)
