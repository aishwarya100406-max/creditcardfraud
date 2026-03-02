import requests

BASE_URL = 'http://localhost:5000'

# Test all routes
routes = [
    ('GET', '/health'),
    ('POST', '/predict'),
    ('POST', '/batch_predict')
]

print("Testing available routes...")
for method, route in routes:
    try:
        if method == 'GET':
            response = requests.get(f'{BASE_URL}{route}')
        else:
            response = requests.post(f'{BASE_URL}{route}', json={})
        print(f"{method} {route}: Status {response.status_code}")
    except Exception as e:
        print(f"{method} {route}: Error - {e}")
