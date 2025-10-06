from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Location

locations_bp = Blueprint('locations', __name__)

@locations_bp.route('/locations')
def list_locations():
    locations = Location.query.all()
    return render_template('locations.html', locations=locations)

@locations_bp.route('/locations/add', methods=['GET', 'POST'])
def add_location():
    if request.method == 'POST':
        location_id = request.form.get('location_id', '').strip()
        name = request.form.get('name', '').strip()
        
        if not location_id or not name:
            flash('Location ID and Name are required.', 'danger')
            return redirect(url_for('locations.add_location'))
        
        existing = Location.query.filter_by(location_id=location_id).first()
        if existing:
            flash(f'Location with ID "{location_id}" already exists.', 'danger')
            return redirect(url_for('locations.add_location'))
        
        location = Location(location_id=location_id, name=name)
        db.session.add(location)
        db.session.commit()
        flash(f'Location "{name}" added successfully.', 'success')
        return redirect(url_for('locations.list_locations'))
    
    return render_template('locations.html', locations=Location.query.all(), show_form=True)

@locations_bp.route('/locations/edit/<location_id>', methods=['GET', 'POST'])
def edit_location(location_id):
    location = Location.query.filter_by(location_id=location_id).first_or_404()
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Location Name is required.', 'danger')
            return redirect(url_for('locations.edit_location', location_id=location_id))
        
        location.name = name
        db.session.commit()
        flash(f'Location "{name}" updated successfully.', 'success')
        return redirect(url_for('locations.list_locations'))
    
    locations = Location.query.all()
    return render_template('locations.html', locations=locations, edit_location=location)
