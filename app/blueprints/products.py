from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/')
@products_bp.route('/products')
def list_products():
    products = Product.query.all()
    return render_template('products.html', products=products)

@products_bp.route('/products/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        product_id = request.form.get('product_id', '').strip()
        name = request.form.get('name', '').strip()
        
        if not product_id or not name:
            flash('Product ID and Name are required.', 'danger')
            return redirect(url_for('products.add_product'))
        
        existing = Product.query.filter_by(product_id=product_id).first()
        if existing:
            flash(f'Product with ID "{product_id}" already exists.', 'danger')
            return redirect(url_for('products.add_product'))
        
        product = Product(product_id=product_id, name=name)
        db.session.add(product)
        db.session.commit()
        flash(f'Product "{name}" added successfully.', 'success')
        return redirect(url_for('products.list_products'))
    
    return render_template('products.html', products=Product.query.all(), show_form=True)

@products_bp.route('/products/edit/<product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    product = Product.query.filter_by(product_id=product_id).first_or_404()
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Product Name is required.', 'danger')
            return redirect(url_for('products.edit_product', product_id=product_id))
        
        product.name = name
        db.session.commit()
        flash(f'Product "{name}" updated successfully.', 'success')
        return redirect(url_for('products.list_products'))
    
    products = Product.query.all()
    return render_template('products.html', products=products, edit_product=product)
