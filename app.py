from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'This simple flask app run on DockerFile'

@app.route('/health')
def health():
    return 'DockerFile is running'
