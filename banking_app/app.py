from flask import Flask, render_template, session, redirect, url_for
from flask_pymongo import PyMongo
from flask_session import Session
from config import Config
import os

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize MongoDB
mongo = PyMongo(app)

# Initialize Session
Session(app)

# Import routes
from routes.auth import auth_bp
from routes.account import account_bp
from routes.transaction import transaction_bp

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(account_bp)
app.register_blueprint(transaction_bp)

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('account.dashboard'))
    return redirect(url_for('auth.login'))

@app.context_processor
def inject_user():
    if 'user_id' in session:
        user = mongo.db.users.find_one({'_id': session['user_id']})
        return {'current_user': user}
    return {'current_user': None}

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
