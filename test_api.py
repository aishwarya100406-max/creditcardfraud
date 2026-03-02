import requests
import json

# API endpoint
BASE_URL = 'http://localhost:5000'

def test_health():
    """Test health endpoint"""
    response = requests.get(f'{BASE_URL}/health')
    print("Health Check:", response.json())

def test_single_prediction():
    """Test single transaction prediction"""
    transaction = {
        'Time': 0,
        'V1': -1.359807, 'V2': -0.072781, 'V3': 2.536347, 'V4': 1.378155,
        'V5': -0.338321, 'V6': 0.462388, 'V7': 0.239599, 'V8': 0.098698,
        'V9': 0.363787, 'V10': 0.090794, 'V11': -0.551600, 'V12': -0.617801,
        'V13': -0.991390, 'V14': -0.311169, 'V15': 1.468177, 'V16': -0.470401,
        'V17': 0.207971, 'V18': 0.025791, 'V19': 0.403993, 'V20': 0.251412,
        'V21': -0.018307, 'V22': 0.277838, 'V23': -0.110474, 'V24': 0.066928,
        'V25': 0.128539, 'V26': -0.189115, 'V27': 0.133558, 'V28': -0.021053,
        'Amount': 149.62
    }
    
    response = requests.post(f'{BASE_URL}/predict', json=transaction)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response Text: {response.text}")
    if response.status_code == 200:
        print("\nSingle Prediction:", json.dumps(response.json(), indent=2))
    else:
        print(f"\nError: {response.text}")

def test_batch_prediction():
    """Test batch prediction"""
    transactions = {
        'transactions': [
            {
                'Time': 0, 'V1': -1.359807, 'V2': -0.072781, 'V3': 2.536347,
                'V4': 1.378155, 'V5': -0.338321, 'V6': 0.462388, 'V7': 0.239599,
                'V8': 0.098698, 'V9': 0.363787, 'V10': 0.090794, 'V11': -0.551600,
                'V12': -0.617801, 'V13': -0.991390, 'V14': -0.311169, 'V15': 1.468177,
                'V16': -0.470401, 'V17': 0.207971, 'V18': 0.025791, 'V19': 0.403993,
                'V20': 0.251412, 'V21': -0.018307, 'V22': 0.277838, 'V23': -0.110474,
                'V24': 0.066928, 'V25': 0.128539, 'V26': -0.189115, 'V27': 0.133558,
                'V28': -0.021053, 'Amount': 149.62
            },
            {
                'Time': 1, 'V1': 1.191857, 'V2': 0.266151, 'V3': 0.166480,
                'V4': 0.448154, 'V5': 0.060018, 'V6': -0.082361, 'V7': -0.078803,
                'V8': 0.085102, 'V9': -0.255425, 'V10': -0.166974, 'V11': 1.612727,
                'V12': 1.065235, 'V13': 0.489095, 'V14': -0.143772, 'V15': 0.635558,
                'V16': 0.463917, 'V17': -0.114805, 'V18': -0.183361, 'V19': -0.145783,
                'V20': -0.069083, 'V21': -0.225775, 'V22': -0.638672, 'V23': 0.101288,
                'V24': -0.339846, 'V25': 0.167170, 'V26': 0.125895, 'V27': -0.008983,
                'V28': 0.014724, 'Amount': 2.69
            }
        ]
    }
    
    response = requests.post(f'{BASE_URL}/batch_predict', json=transactions)
    if response.status_code == 200:
        print("\nBatch Prediction:", json.dumps(response.json(), indent=2))
    else:
        print(f"\nError: {response.text}")

if __name__ == '__main__':
    print("Testing Fraud Detection API...")
    test_health()
    test_single_prediction()
    test_batch_prediction()
