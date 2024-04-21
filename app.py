from flask import Flask, render_template
app = Flask(__name__)

#site aqui

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/eua')
def eua():
    return render_template('indexeua.html')

if __name__ == "__main__":
    app.run(debug=True)
