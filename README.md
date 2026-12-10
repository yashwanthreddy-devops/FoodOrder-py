# QuickBite – Food Ordering Demo

A basic food-ordering web application built with Python and Flask.

## Features
- Browse a sample food menu
- Add items to a session-based shopping cart
- Update quantities and view the total
- Enter delivery details and place a demo order

## Requirements
- Python 3.9 or newer
- pip

## Run locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv

# Windows
venv\\Scripts\\activate

# Linux/macOS
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the application
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Notes
This is a learning/demo project. It does not include a database, user authentication,
real payment processing, or actual delivery integration. Before production use,
set a strong secret key, disable Flask debug mode, add persistent storage and
implement proper validation and security controls.
