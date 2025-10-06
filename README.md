# Inventory Management Web Application

A Flask-based inventory management system with product tracking, location management, and stock movement reporting.

## Features

- **Product Management**: Add, edit, and list products
- **Location Management**: Add, edit, and list storage locations
- **Movement Tracking**: Record product movements with stock in/out functionality
- **Stock Balance Report**: View current stock balances by product and location
- **Responsive UI**: Bootstrap-based interface that works on all devices
- **Clean Architecture**: Organized with Flask blueprints for maintainability

## Tech Stack

- **Backend**: Flask + SQLAlchemy
- **Database**: SQLite
- **Frontend**: Bootstrap 5 + Jinja2 Templates
- **Form Validation**: Flask-WTF

## Database Schema

### Product Table
- `product_id` (String, Primary Key)
- `name` (String)

### Location Table
- `location_id` (String, Primary Key)
- `name` (String)

### ProductMovement Table
- `movement_id` (String, Primary Key)
- `timestamp` (DateTime)
- `from_location` (String, nullable, Foreign Key to Location)
- `to_location` (String, nullable, Foreign Key to Location)
- `product_id` (String, Foreign Key to Product)
- `qty` (Integer)

## Business Logic

The system handles three types of movements:

1. **Stock In**: When `from_location` is blank, the product is moved INTO the `to_location`
2. **Stock Out**: When `to_location` is blank, the product is moved OUT OF the `from_location`
3. **Transfer**: When both locations are specified, stock is transferred between them

## Setup Instructions

### Prerequisites

- Python 3.11 or higher

### Installation

1. Clone or download this repository

2. Install dependencies:
   ```bash
   pip install flask flask-sqlalchemy flask-wtf
   ```

3. Run the application:
   ```bash
   python run.py
   ```

4. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Usage Guide

### Getting Started

1. **Add Products**
   - Navigate to "Products" in the navbar
   - Click "Add New Product"
   - Enter a unique Product ID and Name
   - Click "Add Product"

2. **Add Locations**
   - Navigate to "Locations" in the navbar
   - Click "Add New Location"
   - Enter a unique Location ID and Name
   - Click "Add Location"

3. **Record Movements**
   - Navigate to "Movements" in the navbar
   - Click "Add New Movement"
   - Select a product from the dropdown
   - Choose From/To locations based on movement type:
     - For **Stock In**: Leave "From Location" blank, select "To Location"
     - For **Stock Out**: Select "From Location", leave "To Location" blank
     - For **Transfer**: Select both locations
   - Enter the quantity
   - Click "Add Movement"

4. **View Stock Report**
   - Navigate to "Report" in the navbar
   - See current stock balances for all product-location combinations
   - Negative balances are highlighted in red

### Example Workflow

1. Add a product: `PROD001 - Laptop`
2. Add locations: `WH01 - Main Warehouse`, `STORE01 - Retail Store`
3. Stock in 50 laptops to Main Warehouse:
   - Movement ID: `MOV001`
   - From Location: None
   - To Location: `WH01`
   - Quantity: 50
4. Transfer 20 laptops to Retail Store:
   - Movement ID: `MOV002`
   - From Location: `WH01`
   - To Location: `STORE01`
   - Quantity: 20
5. View the report to see:
   - `PROD001` at `WH01`: Balance = 30
   - `PROD001` at `STORE01`: Balance = 20

## Project Structure

```
inventory-management/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # SQLAlchemy models
│   ├── blueprints/              # Route blueprints
│   │   ├── __init__.py
│   │   ├── products.py          # Product routes
│   │   ├── locations.py         # Location routes
│   │   ├── movements.py         # Movement routes
│   │   └── reports.py           # Report routes
│   └── templates/               # HTML templates
│       ├── base.html            # Base template with navbar
│       ├── products.html        # Product management
│       ├── locations.html       # Location management
│       ├── movements.html       # Movement tracking
│       └── report.html          # Stock balance report
├── config.py                    # Configuration settings
├── run.py                       # Application entry point
└── README.md                    # This file
```

## Notes

- The database file `inventory.db` is created automatically on first run
- All IDs are user-defined strings (not auto-incrementing)
- The system allows negative stock balances (useful for tracking discrepancies)
- Movement timestamps are recorded in UTC
- Form validation ensures data integrity

## Future Enhancements

- Search and filtering functionality
- Export reports to CSV/Excel
- Low-stock alerts
- User authentication
- Bulk import via CSV
- Movement history for individual products
- Delete functionality for products/locations
