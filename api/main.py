from flask import Flask
app = Flask(__name__)

#site aqui

@app.route('/')
def home():
    return 'Hello from vercel'

@app.route('/about')
def abourt():
    return 'About aqui'
