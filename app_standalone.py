from flask import Flask, request, jsonify
import joblib
import pandas as pd
from datetime import datetime

app = Flask(__name__)

# Load trained model
print("Loading model...")
model = joblib.load('models/fraud_detector.pkl')
print("Model loaded successfully!")

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy', 
        'model': 'loaded',
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

@app.route('/predict', methods=['POST'])
def predict():
    """Predict fraud for a transaction"""
    try:
        data = request.get_json()
        df = pd.DataFrame([data])
        
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0]
        
        result = {
            'fraud': bool(prediction),
            'fraud_probability': float(probability[1]),
            'normal_probability': float(probability[0]),
            'risk_level': 'HIGH' if probability[1] > 0.7 else 'MEDIUM' if probability[1] > 0.3 else 'LOW'
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/batch_predict', methods=['POST'])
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
        
        return jsonify({'predictions': results})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    print("\nStarting Fraud Detection API...")
    print("Available endpoints:")
    print("  GET  /health")
    print("  POST /predict")
    print("  POST /batch_predict")
    print("\nServer running on http://127.0.0.1:5000\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
