from flask import Blueprint, render_template, session, redirect, url_for
from models.user import User
from models.transaction import Transaction
from app import mongo

account_bp = Blueprint('account', __name__)
user_model = User(mongo)
transaction_model = Transaction(mongo)

def login_required(f):
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@account_bp.route('/dashboard')
@login_required
def dashboard():
    user = user_model.get_by_id(session['user_id'])
    recent_transactions = transaction_model.get_user_transactions(session['user_id'], 5)
    
    return render_template('dashboard.html', 
                         user=user, 
                         transactions=recent_transactions)

@account_bp.route('/profile')
@login_required
def profile():
    user = user_model.get_by_id(session['user_id'])
    return render_template('profile.html', user=user)
