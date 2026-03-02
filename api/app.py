from flask import Flask, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load trained model
model_path = os.path.join(os.path.dirname(__file__), '..', 'models', 'fraud_detector.pkl')
model = joblib.load(model_path)

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    from datetime import datetime
    return jsonify({
        'status': 'healthy', 
        'model': 'loaded',
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict fraud for a transaction
    Expected JSON format:
    {
        "Time": 0,
        "V1": -1.359807,
        "V2": -0.072781,
        ...
        "V28": -0.021053,
        "Amount": 149.62
    }
    """
    try:
        data = request.get_json()
        
        # Convert to DataFrame
        df = pd.DataFrame([data])
        
        # Make prediction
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
    """
    Predict fraud for multiple transactions
    Expected JSON format:
    {
        "transactions": [
            {"Time": 0, "V1": -1.359807, ..., "Amount": 149.62},
            {"Time": 1, "V1": 1.191857, ..., "Amount": 2.69}
        ]
    }
    """
    try:
        data = request.get_json()
        transactions = data['transactions']
        
        # Convert to DataFrame
        df = pd.DataFrame(transactions)
        
        # Make predictions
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
    app.run(debug=True, host='0.0.0.0', port=5000)
