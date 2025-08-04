from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

def account_owner_required(f):
    @wraps(f)
    def decorated_function(account_id, *args, **kwargs):
        from models.account import Account
        account = Account.query.get(account_id)
        if not account or account.user_id != current_user.id:
            flash('Unauthorized access')
            return redirect(url_for('account.dashboard'))
        return f(account_id, *args, **kwargs)
    return decorated_function

def generate_account_number():
    """Generate a unique account number"""
    import uuid
    return str(uuid.uuid4().int)[:12]

def format_currency(amount):
    """Format amount as currency"""
    return f"${amount:,.2f}"

def validate_transaction(from_account, to_account, amount):
    """Validate a transaction between accounts"""
    if from_account.id == to_account.id:
        return False, "Cannot transfer to the same account"
    
    if amount <= 0:
        return False, "Amount must be greater than 0"
    
    if from_account.balance < amount:
        return False, "Insufficient funds"
    
    return True, None
