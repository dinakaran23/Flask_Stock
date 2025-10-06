from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    from app.blueprints.products import products_bp
    from app.blueprints.locations import locations_bp
    from app.blueprints.movements import movements_bp
    from app.blueprints.reports import reports_bp
    
    app.register_blueprint(products_bp)
    app.register_blueprint(locations_bp)
    app.register_blueprint(movements_bp)
    app.register_blueprint(reports_bp)
    
    with app.app_context():
        db.create_all()
    
    return app
