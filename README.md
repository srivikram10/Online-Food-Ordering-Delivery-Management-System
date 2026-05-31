# Zomiggy - Online Food Ordering & Delivery Management System

A full-stack online food ordering system similar to Zomato and Swiggy, built with Python (Flask), MySQL, HTML, CSS, and JS.

## Features

- **User Module:** Browse restaurants, search for food items, add to cart, checkout, track order history.
- **Restaurant Module:** Manage menu (add food items), accept/update order status.
- **Delivery Module:** View assigned orders, update delivery status (picked up, delivered).
- **Admin Module:** View system-wide analytics (total users, restaurants, orders, revenue).

## Tech Stack

- **Frontend:** HTML5, CSS3 (Vanilla for rich custom aesthetics), JavaScript
- **Backend:** Python (Flask)
- **Database:** MySQL

## Prerequisites

- Python 3.8+
- MySQL Server (e.g., XAMPP, WAMP, or standalone)

## Setup Instructions

### 1. Database Configuration
1. Open `db.py` and `init_db.py`.
2. Update the MySQL credentials (specifically the `password` field) to match your local MySQL setup. By default, it uses `root` and an empty password.

### 2. Initialize Database
Run the initialization script to create the schema and tables:
```bash
python init_db.py
```

### 3. Install Dependencies
Create a virtual environment and install the required packages:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Run the Application
Start the Flask development server:
```bash
python app.py
```

Open your browser and navigate to `http://localhost:5000`.

## Default Test Accounts
- **Admin:** Email: `admin@foodapp.com`, Password: `password123` (Note: register this user in the app if the DB script didn't set the correct password hash).

## UI Design
The UI features a modern, responsive design with dynamic hover effects, beautiful gradients, and a user-friendly layout specifically tailored for food delivery.
