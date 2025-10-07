# from flask import Flask, render_template, redirect, url_for, request, flash
# from models import db, Customer
# from forms import CustomerForm
# import os

# app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# app.config['SECRET_KEY'] = 'secretkey'

# db.init_app(app)

# @app.before_first_request
# def create_tables():
#     db.create_all()

# @app.route('/')
# def index():
#     customers = Customer.query.all()
#     return render_template('index.html', customers=customers)

# @app.route('/add', methods=['GET', 'POST'])
# def add_customer():
#     form = CustomerForm()
#     if form.validate_on_submit():
#         customer = Customer(
#             name=form.name.data,
#             email=form.email.data,
#             phone=form.phone.data,
#             notes=form.notes.data
#         )
#         db.session.add(customer)
#         db.session.commit()
#         flash('Customer added successfully!', 'success')
#         return redirect(url_for('index'))
#     return render_template('add_customer.html', form=form)

# @app.route('/edit/<int:customer_id>', methods=['GET', 'POST'])
# def edit_customer(customer_id):
#     customer = Customer.query.get_or_404(customer_id)
#     form = CustomerForm(obj=customer)
#     if form.validate_on_submit():
#         customer.name = form.name.data
#         customer.email = form.email.data
#         customer.phone = form.phone.data
#         customer.notes = form.notes.data
#         db.session.commit()
#         flash('Customer updated successfully!', 'success')
#         return redirect(url_for('index'))
#     return render_template('edit_customer.html', form=form)

# @app.route('/delete/<int:customer_id>', methods=['POST'])
# def delete_customer(customer_id):
#     customer = Customer.query.get_or_404(customer_id)
#     db.session.delete(customer)
#     db.session.commit()
#     flash('Customer deleted successfully!', 'danger')
#     return redirect(url_for('index'))

# if __name__ == '__main__':
#     app.run(debug=True)





from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from forms import CustomerForm
from models import db, Customer

app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key'

# Initialize extensions
db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def index():
    customers = Customer.query.all()
    return render_template('index.html', customers=customers)

@app.route('/add', methods=['GET', 'POST'])
def add_customer():
    form = CustomerForm()
    if form.validate_on_submit():
        new_customer = Customer(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            notes=form.notes.data
        )
        db.session.add(new_customer)
        db.session.commit()
        flash('Customer added successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('add_customer.html', form=form)

@app.route('/edit/<int:customer_id>', methods=['GET', 'POST'])
def edit_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    form = CustomerForm(obj=customer)
    if form.validate_on_submit():
        customer.name = form.name.data
        customer.email = form.email.data
        customer.phone = form.phone.data
        customer.notes = form.notes.data
        db.session.commit()
        flash('Customer updated successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('edit_customer.html', form=form)

@app.route('/delete/<int:customer_id>', methods=['POST'])
def delete_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)
    db.session.delete(customer)
    db.session.commit()
    flash('Customer deleted successfully!', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
