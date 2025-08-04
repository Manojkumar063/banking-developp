from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId
import uuid

class User:
    def __init__(self, mongo):
        self.mongo = mongo
    
    def create_user(self, username, email, password, full_name, phone):
        password_hash = generate_password_hash(password)
        account_number = self.generate_account_number()
        
        user_data = {
            'username': username,
            'email': email,
            'password': password_hash,
            'full_name': full_name,
            'phone': phone,
            'account_number': account_number,
            'balance': 1000.00,  # Starting balance
            'is_active': True,
            'created_at': datetime.utcnow()
        }
        
        result = self.mongo.db.users.insert_one(user_data)
        return result.inserted_id
        
    def authenticate(self, username, password):
        user = self.mongo.db.users.find_one({'username': username})
        if user and check_password_hash(user['password'], password):
            return user
        return None
    
    def get_by_id(self, user_id):
        return self.mongo.db.users.find_one({'_id': ObjectId(user_id)})
    
    def get_by_account_number(self, account_number):
        return self.mongo.db.users.find_one({'account_number': account_number})
    
    def update_balance(self, user_id, new_balance):
        return self.mongo.db.users.update_one(
            {'_id': ObjectId(user_id)},
            {'$set': {'balance': new_balance}}
        )
    
    def generate_account_number(self):
        return str(uuid.uuid4().int)[:10]
