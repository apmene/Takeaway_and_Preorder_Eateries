from flask import flash
from flask_pymongo import PyMongo
from . import db, bcrypt, login_manager
from werkzeug.security import generate_password_hash, check_password_hash
from bson import ObjectId 
from flask_login import UserMixin, current_user
from wtforms import ValidationError

@login_manager.user_loader
def load_user(user_id):
    if ObjectId.is_valid(user_id):
        eatery_data = db.eatery.find_one({"_id": ObjectId(user_id)})
        if eatery_data:
            return Eatery(name = eatery_data['name'],
                    manager_name = eatery_data['manager_name'],
                    phone_number=eatery_data['phone_number'],
                    email_id=eatery_data['email_id'],
                    working_hours= eatery_data['working_hours'],
                    description= eatery_data['description'],
                    username=eatery_data['username'],
                    password_hash=eatery_data['password'],
                    user_id = str(eatery_data['_id']))
    return None


class Eatery(UserMixin):
    def __init__(self,name,manager_name,phone_number,email_id,username,description,working_hours,code = None,password=None,password_hash=None,user_id=None):
        self.name = name
        self.manager_name = manager_name
        self.phone_number = phone_number
        self.email_id = email_id
        self.username = username
        self.password_hash = password_hash or bcrypt.generate_password_hash(password) 
        self.user_id = user_id
        self.code = code
        self.description = description
        self.working_hours = working_hours
        self.home_page_pic_name = self.get_home_page_pic_name(name = self.name)

    def get_id(self):
        return str(self.user_id)

    @property
    def password(self):
        raise AttributeError('Password is not readable')
    
    def check_password_correction(self,attempted_password):
        return bcrypt.check_password_hash(self.password_hash, attempted_password)
        
    def save_to_database(self):
        result = db.eatery.insert_one({
            "name" : self.name,
            "manager_name" : self.manager_name,
            "phone_number" : self.phone_number,
            "email_id": self.email_id,
            "username" : self.username,
            "password" : self.password_hash,
            "code": self.code,
            "description" : self.description,
            "working_hours" : self.working_hours,
            "home_page_pic_name" : self.home_page_pic_name
        })
        self.user_id = str(result.inserted_id)

    def reset_password(self,username,new_plain_text_password):
        self.password_hash = bcrypt.generate_password_hash(new_plain_text_password)
        db.eatery.update_one(
            {"username" : username},
            {"$set":{"password" : self.password_hash}}
        )

    @staticmethod
    def find_by_name(name):
        eatery_data = db.eatery.find_one({"name": name})
        if eatery_data:
            return Eatery(name=eatery_data['name'],
                          manager_name = eatery_data['manager_name'],
                          phone_number=eatery_data['phone_number'],
                          email_id = eatery_data['email_id'],
                          username = eatery_data['username'],
                          password_hash=eatery_data['password'],
                          working_hours=eatery_data['working_hours'],
                          description= eatery_data['description'],
                          user_id = str(eatery_data['_id']))
        else:
            return None
    
    @staticmethod
    def find_by_phone_number(phone_number):
        eatery_data = db.eatery.find_one({"phone_number" : phone_number})
        if eatery_data:
            return Eatery(name=eatery_data['name'],
                          manager_name = eatery_data['manager_name'],
                          phone_number=eatery_data['phone_number'],
                          email_id = eatery_data['email_id'],
                          username = eatery_data['username'],
                          password_hash=eatery_data['password'],
                          working_hours=eatery_data['working_hours'],
                          description= eatery_data['description'],
                          user_id = str(eatery_data['_id']))
        else:
            return None
    
    @staticmethod
    def find_by_email_id(email_id):
        eatery_data = db.eatery.find_one({"email_id" : email_id})
        if eatery_data:
            return Eatery(name=eatery_data['name'],
                          manager_name = eatery_data['manager_name'],
                          phone_number=eatery_data['phone_number'],
                          email_id = eatery_data['email_id'],
                          username = eatery_data['username'],
                          password_hash=eatery_data['password'],
                          working_hours=eatery_data['working_hours'],
                          description= eatery_data['description'],
                          user_id = str(eatery_data['_id']))
        else:
            return None
    
    @staticmethod
    def find_by_username(username):
        eatery_data = db.eatery.find_one({"username" : username})
        if eatery_data:
            return Eatery(name=eatery_data['name'],
                          manager_name = eatery_data['manager_name'],
                          phone_number=eatery_data['phone_number'],
                          email_id = eatery_data['email_id'],
                          username = eatery_data['username'],
                          password_hash=eatery_data['password'],
                          working_hours=eatery_data['working_hours'],
                          description= eatery_data['description'],
                          user_id = str(eatery_data['_id']))
        else:
            return None
        
    @staticmethod
    def get_home_page_pic_name(name):
        words = name.split(" ")
        #pic_name = "".join(words)
        pic_name = "_".join(words)
        pic_name += ".jpg"
        return pic_name

    @staticmethod
    def get_pending_orders_by_eatery(eatery_name):
        pending_orders = list(db.order.find({"eatery_name": eatery_name, "status": "pending"}))
        return pending_orders
   
class Item():
    def __init__(self,name=None,eatery=None,item_id=None,description=None,unit_price=None):
        self.name = name
        self.eatery = eatery
        self.item_id = item_id
        self.description = description
        self.unit_price = unit_price
    
    #for deletion from the cart to work
    def __hash__(self):
        # Define a hash based on unique attributes (e.g., item_id)
        return hash(self.item_id)

    def __eq__(self, other):
        # Equality check for item comparison
        return isinstance(other, Item) and self.item_id == other.item_id
    
    def total_price(self,quantity):
        return self.unit_price*quantity

    @staticmethod
    def find_by_item_id(item_id):
        item_data = db.item.find_one({"item_id": item_id})
        if item_data:
            return Item(name=item_data['name'],eatery = item_data['eatery'],item_id = item_data['item_id'],description = item_data['description'], unit_price=item_data['unit_price'])
        else:
            return None        

    @staticmethod
    def find_by_eatery_name(eatery_name):
        return list(db.item.find({"eatery" : eatery_name}))


    @staticmethod  
    def add_new_item(name, eatery, description, unit_price):
        last_item = db.item.find_one(sort=[("item_id", -1)])
        if last_item:
            last_id = last_item['item_id']
            prefix, num = last_id.split('_')
            new_id = f"{prefix}_{int(num) + 1:03d}"
        else:
            new_id = "FK_001"

        new_item = {
            "name": name,
            "eatery": eatery,
            "item_id": new_id,
            "description": description,
            "unit_price": unit_price
        }
        db.item.insert_one(new_item)
        # return new_id

  
   


   

    
    
