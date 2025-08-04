from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify
from models.user import User
from models.transaction import Transaction
from app import mongo
from datetime import datetime

transaction_bp = Blueprint('transaction', __name__)
user_model = User(mongo)
transaction_model = Transaction(mongo)

def login_required(f):
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@transaction_bp.route('/transfer', methods=['GET', 'POST'])
@login_required
def transfer():
    if request.method == 'POST':
        recipient_account = request.form['recipient_account']
        amount = float(request.form['amount'])
        description = request.form['description']
        
        # Get sender info
        sender = user_model.get_by_id(session['user_id'])
        
        # Get recipient info
        recipient = user_model.get_by_account_number(recipient_account)
        
        if not recipient:
            flash('Recipient account not found!', 'error')
            return render_template('transfer.html')
        
        if amount <= 0:
            flash('Amount must be positive!', 'error')
            return render_template('transfer.html')
        
        if sender['balance'] < amount:
            flash('Insufficient balance!', 'error')
            return render_template('transfer.html')
        
        # Perform transfer
        try:
            # Update balances
            new_sender_balance = sender['balance'] - amount
            new_recipient_balance = recipient['balance'] + amount
            
            user_model.update_balance(sender['_id'], new_sender_balance)
            user_model.update_balance(recipient['_id'], new_recipient_balance)
            
            # Record transactions
            transaction_model.create_transaction(
                sender['_id'], 'debit', amount, 
                f"Transfer to {recipient['full_name']}", 
                recipient_account, recipient['full_name']
            )
            
            transaction_model.create_transaction(
                recipient['_id'], 'credit', amount,
                f"Transfer from {sender['full_name']}",
                sender['account_number'], sender['full_name']
            )
            
            flash(f'Successfully transferred ${amount:.2f} to {recipient["full_name"]}', 'success')
            return redirect(url_for('account.dashboard'))
            
        except Exception as e:
            flash('Transfer failed. Please try again.', 'error')
    
    return render_template('transfer.html')

@transaction_bp.route('/history')
@login_required
def history():
    transactions = transaction_model.get_user_transactions(session['user_id'], 50)
    return render_template('history.html', transactions=transactions)

@transaction_bp.route('/api/balance')
@login_required
def get_balance():
    user = user_model.get_by_id(session['user_id'])
    return jsonify({'balance': user['balance']})
