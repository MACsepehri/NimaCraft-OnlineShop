from flask import Flask,render_template,redirect,session,request
from dotenv import load_dotenv

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)