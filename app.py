from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 Hello from Flask, running locally with Docker!"

if __name__ == '__main__':
    # host=0.0.0.0 makes the app accessible outside the container
    app.run(host='0.0.0.0', port=5000)
