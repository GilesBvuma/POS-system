from flask_login import UserMixin
from . import db                                          #this line imports the db(database) object from your __init__.py file [db = SQLAlchemy() is how Flask connects to the database using SQLAlchemy which is a python ORM]

class Product(db.Model):                                  #defines a new table called Product in your database[Product inherits from db.Model, which tells SQLALchaemy this should be turned into a real database]
    id = db.Column(db.Integer, primary_key=True)          #CREATES Column called id TYPE:integer PRIMARY KEY
    name = db.Column(db.String(100), nullable=False)      #CREATES Column called name TYPE:string
    price = db.Column(db.Float,nullable=False)            #CREATES Column called price TYPE:Float
    quantity = db.Column(db.Integer,nullable = False)     #CREATES Column called quantity TYPE:name

    def __repr__(self):                                   #This is a magic method in Python used when printing the object in the terminal or logs.
        return f'<Product {self.name}>'                   #If you type print(product) in Python, it will show something like <Product Toothpaste>
    
class User(UserMixin,db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150),unique=True, nullable=False)
    username= db.Column(db.String(150), nullable=False,unique=True)
    password = db.Column(db.String(150), nullable=False)
#This model defines how products are structured in your POS system . Every product must have a name, price, and quantity and each product is automatically given a unique ID