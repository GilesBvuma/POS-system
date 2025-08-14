from flask import Blueprint, render_template, request, redirect, url_for #render_template is to load and return HTML files from the templates folder . Redirect sends a user to another page 
from .models import Product
from flask_login import login_required 
from flask import flash
from . import db

main = Blueprint('main', __name__,url_prefix='/')                             #Defines a blueprint named main 

@main.route('/')
@login_required
def home():
    search_query = request.args.get('q')                        #Get the value of the 'q' parameter from the search form

    if search_query:
        products = Product.query.filter(Product.name.ilike(f"%{search_query}%")).all() #Filter products by name using case_insentive partial match
    else:
        products = Product.query.all()                          # fetches all rows from the products table if no search shows
    return render_template('home.html', products=products , search_query=search_query)      # Loads the home.html file.Sends it the product list via the products variable so it can display them.

@main.route('/add',methods=['GET','POST'])                      # GET show the form POST process form data add product to the database
def add_product():                                            
    if request .method =='POST':                                #if the form was submitted ,(method is POST) then continue processing 
        name = request.form['name']                             #These lines extract the user inputs from the form (<input>elements )which will be in the HTML
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])

        new_product = Product(name=name,price=price,quantity=quantity)
        db.session.add(new_product)                              # tells SQLAlchemy to prepare this object for insertion
        db.session.commit()                                      #  saves it to the actual database permanently

        return redirect(url_for('main.home'))                    #After saving the product, the user is redirected back to the homepage ('/') using the function name 'main.home'
    return render_template('add_product.html')                  #ELSE If the user visited /add using GET, this line shows them the form to fill in.


@main.route('/edit/<int:product_id>',methods=['GET','POST'])
@login_required
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)               #Product is first imported at the top from models.py where the Product class is , which holds Id , name, price and quanity

    if request.method == 'POST':
        product.name =request.form['name'].strip()
        product.price =float(request.form['price'])
        product.quantity = int(request.form['quantity'])

        db.session.commit()
        flash('Product updated successfully.')
        return redirect(url_for('main.home'))
    return render_template('edit_product.html', product=product)


@main.route('/delete/<int:product_id>', methods=['POST'])
@login_required

def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()

    flash('Product deleted successfully.')
    return redirect(url_for('main.home'))


#url_for helps you get the URL for a specific page by using the name of the function that handles that page.For example, url_for('main.home') will return '/', which is the homepage URL