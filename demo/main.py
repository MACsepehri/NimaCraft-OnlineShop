from flask import Flask,render_template,redirect,session,request
from dotenv import load_dotenv
from bp import dashboard_bp

app = Flask(__name__)
app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)