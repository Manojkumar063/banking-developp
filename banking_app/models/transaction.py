from datetime import datetime
from bson.objectid import ObjectId

class Transaction:
    def __init__(self, mongo):
        self.mongo = mongo
    
    def create_transaction(self, user_id, transaction_type, amount, description, 
                         recipient_account=None, recipient_name=None):
        transaction_data = {
            'user_id': ObjectId(user_id),
            'type': transaction_type,  # 'credit', 'debit', 'transfer'
            'amount': float(amount),
            'description': description,
            'recipient_account': recipient_account,
            'recipient_name': recipient_name,
            'timestamp': datetime.utcnow(),
            'status': 'completed'
        }
        
        result = self.mongo.db.transactions.insert_one(transaction_data)
        return result.inserted_id
    
    def get_user_transactions(self, user_id, limit=10):
        return list(self.mongo.db.transactions.find(
            {'user_id': ObjectId(user_id)}
        ).sort('timestamp', -1).limit(limit))
    
    def get_transaction_history(self, user_id, start_date=None, end_date=None):
        query = {'user_id': ObjectId(user_id)}
        
        if start_date and end_date:
            query['timestamp'] = {
                '$gte': start_date,
                '$lte': end_date
            }
        
        return list(self.mongo.db.transactions.find(query).sort('timestamp', -1))
