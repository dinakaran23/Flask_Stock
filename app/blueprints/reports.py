from flask import Blueprint, render_template
from app import db
from app.models import Product, Location, ProductMovement
from sqlalchemy import func

reports_bp = Blueprint('reports', __name__)

def calculate_stock_balance():
    products = Product.query.all()
    locations = Location.query.all()
    
    balances = {}
    
    for product in products:
        for location in locations:
            key = (product.product_id, location.location_id)
            balances[key] = {
                'product_id': product.product_id,
                'product_name': product.name,
                'location_id': location.location_id,
                'location_name': location.name,
                'balance': 0
            }
    
    movements = ProductMovement.query.all()
    
    for movement in movements:
        if movement.from_location:
            key = (movement.product_id, movement.from_location)
            if key in balances:
                balances[key]['balance'] -= movement.qty
        
        if movement.to_location:
            key = (movement.product_id, movement.to_location)
            if key in balances:
                balances[key]['balance'] += movement.qty
    
    return sorted(balances.values(), key=lambda x: (x['product_id'], x['location_id']))

@reports_bp.route('/report')
def view_report():
    balances = calculate_stock_balance()
    return render_template('report.html', balances=balances)
