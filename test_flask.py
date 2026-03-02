from flask import Flask, render_template
import os

app = Flask(__name__)

print(f"Template folder: {app.template_folder}")
print(f"Static folder: {app.static_folder}")
print(f"Templates exist: {os.path.exists('templates/index.html')}")
print(f"Static CSS exists: {os.path.exists('static/style.css')}")
print(f"Static JS exists: {os.path.exists('static/script.js')}")

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    print("\nStarting test server on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
