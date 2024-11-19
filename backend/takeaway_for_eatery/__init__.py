from flask import Flask
from flask_pymongo import PyMongo
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
app = Flask(__name__)
app.config["MONGO_URI"] = "mongodb+srv://generaluser:takeawaygroup3oops@oops-project-group3-tak.oxke0.mongodb.net/takeaway"
app.config["SECRET_KEY"] = '1249332c31f5ebd2851512c2459d0794784677982a4166ed15bfc5028c3409dd'    
db = PyMongo(app).db
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login_page'
login_manager.login_message = "Please log in to access this page."
from takeaway_for_eatery import routes
