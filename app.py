from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Emotion Detection WebApp"

if __name__ == '__main__':
    app.run(debug=True)