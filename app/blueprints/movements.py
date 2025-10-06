from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Product, Location, ProductMovement
from datetime import datetime

movements_bp = Blueprint('movements', __name__)

@movements_bp.route('/movements')
def list_movements():
    movements = ProductMovement.query.order_by(ProductMovement.timestamp.desc()).all()
    products = Product.query.all()
    locations = Location.query.all()
    return render_template('movements.html', movements=movements, products=products, locations=locations)

@movements_bp.route('/movements/add', methods=['GET', 'POST'])
def add_movement():
    if request.method == 'POST':
        movement_id = request.form.get('movement_id', '').strip()
        product_id = request.form.get('product_id', '').strip()
        from_location = request.form.get('from_location', '').strip()
        to_location = request.form.get('to_location', '').strip()
        qty_str = request.form.get('qty', '').strip()
        
        if not movement_id or not product_id or not qty_str:
            flash('Movement ID, Product, and Quantity are required.', 'danger')
            return redirect(url_for('movements.add_movement'))
        
        if not from_location and not to_location:
            flash('At least one of From Location or To Location must be specified.', 'danger')
            return redirect(url_for('movements.add_movement'))
        
        try:
            qty = int(qty_str)
            if qty <= 0:
                flash('Quantity must be a positive integer.', 'danger')
                return redirect(url_for('movements.add_movement'))
        except ValueError:
            flash('Quantity must be a valid integer.', 'danger')
            return redirect(url_for('movements.add_movement'))
        
        existing = ProductMovement.query.filter_by(movement_id=movement_id).first()
        if existing:
            flash(f'Movement with ID "{movement_id}" already exists.', 'danger')
            return redirect(url_for('movements.add_movement'))
        
        product = Product.query.filter_by(product_id=product_id).first()
        if not product:
            flash(f'Product with ID "{product_id}" does not exist.', 'danger')
            return redirect(url_for('movements.add_movement'))
        
        if from_location:
            loc = Location.query.filter_by(location_id=from_location).first()
            if not loc:
                flash(f'From Location "{from_location}" does not exist.', 'danger')
                return redirect(url_for('movements.add_movement'))
        
        if to_location:
            loc = Location.query.filter_by(location_id=to_location).first()
            if not loc:
                flash(f'To Location "{to_location}" does not exist.', 'danger')
                return redirect(url_for('movements.add_movement'))
        
        movement = ProductMovement(
            movement_id=movement_id,
            product_id=product_id,
            from_location=from_location if from_location else None,
            to_location=to_location if to_location else None,
            qty=qty,
            timestamp=datetime.utcnow()
        )
        db.session.add(movement)
        db.session.commit()
        flash(f'Movement "{movement_id}" added successfully.', 'success')
        return redirect(url_for('movements.list_movements'))
    
    products = Product.query.all()
    locations = Location.query.all()
    movements = ProductMovement.query.order_by(ProductMovement.timestamp.desc()).all()
    return render_template('movements.html', movements=movements, products=products, locations=locations, show_form=True)
