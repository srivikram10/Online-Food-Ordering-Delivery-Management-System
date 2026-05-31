from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from db import get_db_connection

from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'default_secret_key')

@app.route('/')
def index():
    return render_template('index.html')

# --- AUTHENTICATION ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        phone = request.form['phone']
        address = request.form['address']
        role = request.form.get('role', 'user')

        conn = get_db_connection()
        if not conn:
            flash("Database connection failed", "danger")
            return redirect(url_for('register'))
        
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO Users (name, email, password, phone, address, role) VALUES (%s, %s, %s, %s, %s, %s)",
                           (name, email, password, phone, address, role))
            conn.commit()
            flash("Registration successful. Please login.", "success")
            return redirect(url_for('login'))
        except Exception as e:
            conn.rollback()
            flash("Error: Email already exists or invalid data.", "danger")
        finally:
            cursor.close()
            conn.close()

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        if not conn:
            flash("Database connection failed", "danger")
            return redirect(url_for('login'))

        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['user_id']
            session['name'] = user['name']
            session['role'] = user['role']
            flash("Logged in successfully!", "success")
            
            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif user['role'] == 'restaurant':
                return redirect(url_for('restaurant_dashboard'))
            elif user['role'] == 'delivery':
                return redirect(url_for('delivery_dashboard'))
            else:
                return redirect(url_for('restaurants_list'))
        else:
            flash("Invalid email or password", "danger")

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully.", "success")
    return redirect(url_for('index'))

# --- USER ROUTES ---
@app.route('/restaurants')
def restaurants_list():
    cuisine = request.args.get('cuisine', '').strip()
    search  = request.args.get('search', '').strip()

    conn = get_db_connection()
    if not conn:
        return "DB Error", 500
    cursor = conn.cursor(dictionary=True)

    if cuisine:
        # Return restaurants that serve at least one item in the given cuisine/category
        cursor.execute("""
            SELECT DISTINCT r.* FROM Restaurants r
            JOIN Food_Items f ON f.restaurant_id = r.restaurant_id
            WHERE LOWER(f.category) LIKE %s
        """, (f'%{cuisine.lower()}%',))
    elif search:
        cursor.execute("""
            SELECT * FROM Restaurants
            WHERE LOWER(restaurant_name) LIKE %s OR LOWER(location) LIKE %s
        """, (f'%{search.lower()}%', f'%{search.lower()}%'))
    else:
        cursor.execute("SELECT * FROM Restaurants")

    restaurants = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('restaurants.html', restaurants=restaurants,
                           active_cuisine=cuisine, search=search)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        address = request.form['address']
        
        cursor.execute("""
            UPDATE Users 
            SET name = %s, phone = %s, address = %s 
            WHERE user_id = %s
        """, (name, phone, address, session['user_id']))
        conn.commit()
        session['user_name'] = name # Update session name
        flash("Profile updated successfully!", "success")
        
    cursor.execute("SELECT * FROM Users WHERE user_id = %s", (session['user_id'],))
    user_data = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return render_template('profile.html', user=user_data)

@app.route('/food_search')
def food_search():
    q = request.args.get('q', '').strip()
    results = []

    # Common spelling corrections for Indian food names
    CORRECTIONS = {
        'briyani': 'biryani', 'biriyani': 'biryani', 'bryani': 'biryani',
        'dosai': 'dosa', 'idli': 'idly', 'idlies': 'idly',
        'sambar': 'sambar', 'sambhar': 'sambar',
        'vade': 'vada', 'wada': 'vada',
        'parata': 'parotta', 'paratha': 'parotta',
        'naan': 'bread', 'rotti': 'roti',
        'curd': 'curd', 'lassi': 'lassi',
        'icecream': 'ice cream', 'ice-cream': 'ice cream',
        'choclate': 'chocolate', 'choco': 'chocolate',
        'coffe': 'coffee', 'cofee': 'coffee',
        'burgur': 'burger', 'burgar': 'burger',
        'piza': 'pizza', 'pizaa': 'pizza',
        'frie': 'fries', 'frys': 'fries',
        'noodels': 'noodles', 'nudels': 'noodles',
    }

    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        if q:
            # Apply spelling corrections word by word
            words_raw = q.lower().split()
            words = [CORRECTIONS.get(w, w) for w in words_raw if len(w) >= 2]

            if words:
                # STRICT: every word must appear in food_name only
                conditions = " AND ".join(["LOWER(f.food_name) LIKE %s"] * len(words))
                params = [f'%{w}%' for w in words]

                sql = f"""
                    SELECT f.*, r.restaurant_name, r.location, r.restaurant_id
                    FROM Food_Items f
                    JOIN Restaurants r ON f.restaurant_id = r.restaurant_id
                    WHERE f.is_available = 1 AND ({conditions})
                    ORDER BY f.food_name
                    LIMIT 100
                """
                cursor.execute(sql, params)
                results = cursor.fetchall()

                # If still empty, try matching any single word in food_name
                if not results and len(words) > 1:
                    or_conditions = " OR ".join(["LOWER(f.food_name) LIKE %s"] * len(words))
                    or_params = [f'%{w}%' for w in words]
                    sql_or = f"""
                        SELECT f.*, r.restaurant_name, r.location, r.restaurant_id
                        FROM Food_Items f
                        JOIN Restaurants r ON f.restaurant_id = r.restaurant_id
                        WHERE f.is_available = 1 AND ({or_conditions})
                        ORDER BY
                            CASE WHEN LOWER(f.food_name) LIKE %s THEN 0 ELSE 1 END,
                            f.food_name
                        LIMIT 100
                    """
                    cursor.execute(sql_or, or_params + [f'%{words[0]}%'])
                    results = cursor.fetchall()
        else:
            cursor.execute("""
                SELECT f.*, r.restaurant_name, r.location, r.restaurant_id
                FROM Food_Items f
                JOIN Restaurants r ON f.restaurant_id = r.restaurant_id
                WHERE f.is_available = 1
                ORDER BY f.category, f.food_name
                LIMIT 80
            """)
            results = cursor.fetchall()

        cursor.close()
        conn.close()
    return render_template('food_search.html', results=results, query=q)


@app.route('/menu/<int:restaurant_id>')
def menu(restaurant_id):
    conn = get_db_connection()
    if not conn:
        return "DB Error", 500
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Restaurants WHERE restaurant_id = %s", (restaurant_id,))
    restaurant = cursor.fetchone()
    
    cursor.execute("SELECT * FROM Food_Items WHERE restaurant_id = %s AND is_available = 1", (restaurant_id,))
    foods = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('menu.html', restaurant=restaurant, foods=foods)

@app.route('/add_to_cart/<int:food_id>', methods=['POST'])
def add_to_cart(food_id):
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))
        
    quantity = int(request.form.get('quantity', 1))
    
    if 'cart' not in session:
        session['cart'] = {}
        
    cart = session['cart']
    food_id_str = str(food_id)
    
    if food_id_str in cart:
        cart[food_id_str] += quantity
    else:
        cart[food_id_str] = quantity
        
    session.modified = True
    flash("Item added to cart", "success")
    return redirect(request.referrer)

@app.route('/cart')
def cart():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))
        
    cart_items = []
    total = 0
    
    if 'cart' in session and session['cart']:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            for food_id_str, qty in session['cart'].items():
                cursor.execute("SELECT * FROM Food_Items WHERE food_id = %s", (int(food_id_str),))
                food = cursor.fetchone()
                if food:
                    food['quantity'] = qty
                    food['subtotal'] = float(food['price']) * qty
                    total += food['subtotal']
                    cart_items.append(food)
            cursor.close()
            conn.close()
            
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if 'user_id' not in session or session['role'] != 'user':
        return redirect(url_for('login'))
        
    if 'cart' not in session or not session['cart']:
        flash("Your cart is empty", "warning")
        return redirect(url_for('restaurants_list'))
        
    if request.method == 'POST':
        # Place order
        conn = get_db_connection()
        if not conn:
            return "DB Error", 500
            
        cursor = conn.cursor(dictionary=True)
        try:
            # Simple assumption: all items in cart belong to the same restaurant for this prototype
            # In a real app, we'd group by restaurant or restrict cart to 1 restaurant
            
            # Find restaurant id from first item
            first_food_id = list(session['cart'].keys())[0]
            cursor.execute("SELECT restaurant_id FROM Food_Items WHERE food_id = %s", (int(first_food_id),))
            res = cursor.fetchone()
            restaurant_id = res['restaurant_id']
            
            # Calculate total
            total = 0
            items_to_insert = []
            for food_id_str, qty in session['cart'].items():
                cursor.execute("SELECT price FROM Food_Items WHERE food_id = %s", (int(food_id_str),))
                food = cursor.fetchone()
                price = float(food['price'])
                total += price * qty
                items_to_insert.append((int(food_id_str), qty, price))
                
            # Insert Order
            cursor.execute("INSERT INTO Orders (user_id, restaurant_id, total_amount, payment_status) VALUES (%s, %s, %s, %s)",
                           (session['user_id'], restaurant_id, total, 'completed')) # Simulating completed payment
            order_id = cursor.lastrowid
            
            # Insert Order Items
            for item in items_to_insert:
                cursor.execute("INSERT INTO Order_Items (order_id, food_id, quantity, price) VALUES (%s, %s, %s, %s)",
                               (order_id, item[0], item[1], item[2]))
                               
            conn.commit()
            session.pop('cart', None)
            flash("Order placed successfully!", "success")
            return redirect(url_for('orders'))
        except Exception as e:
            conn.rollback()
            flash("Error placing order.", "danger")
        finally:
            cursor.close()
            conn.close()
            
    return render_template('checkout.html')

@app.route('/orders')
def orders():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    if not conn:
        return "DB Error", 500
        
    cursor = conn.cursor(dictionary=True)
    if session['role'] == 'user':
        cursor.execute("""
            SELECT o.*, r.restaurant_name 
            FROM Orders o 
            JOIN Restaurants r ON o.restaurant_id = r.restaurant_id 
            WHERE o.user_id = %s ORDER BY o.created_at DESC
        """, (session['user_id'],))
    elif session['role'] == 'restaurant':
        cursor.execute("""
            SELECT o.*, u.name as user_name 
            FROM Orders o 
            JOIN Users u ON o.user_id = u.user_id 
            JOIN Restaurants r ON o.restaurant_id = r.restaurant_id 
            WHERE r.owner_id = %s ORDER BY o.created_at DESC
        """, (session['user_id'],))
    else:
        cursor.close()
        conn.close()
        return redirect(url_for('index'))
        
    orders_list = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('orders.html', orders=orders_list)

@app.route('/track_order/<int:order_id>')
def track_order(order_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get order details
    cursor.execute("""
        SELECT o.*, r.restaurant_name, r.location as res_location, u.name as customer_name, u.address as customer_address
        FROM Orders o 
        JOIN Restaurants r ON o.restaurant_id = r.restaurant_id 
        JOIN Users u ON o.user_id = u.user_id
        WHERE o.order_id = %s
    """, (order_id,))
    order = cursor.fetchone()
    
    if not order:
        cursor.close()
        conn.close()
        flash("Order not found.", "danger")
        return redirect(url_for('orders'))
        
    # Security check: only the user who placed it or the restaurant owner or delivery person or admin can track
    # For simplicity, we'll check if it's the customer's order
    if session['role'] == 'user' and order['user_id'] != session['user_id']:
        cursor.close()
        conn.close()
        return "Access Denied", 403

    # Get delivery person details if assigned
    cursor.execute("""
        SELECT u.name, u.phone, d.delivery_status
        FROM Delivery d
        JOIN Users u ON d.delivery_person_id = u.user_id
        WHERE d.order_id = %s
    """, (order_id,))
    delivery = cursor.fetchone()
    
    # Get items
    cursor.execute("""
        SELECT oi.*, f.food_name 
        FROM Order_Items oi
        JOIN Food_Items f ON oi.food_id = f.food_id
        WHERE oi.order_id = %s
    """, (order_id,))
    items = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('track_order.html', order=order, delivery=delivery, items=items)

# --- RESTAURANT ROUTES ---
@app.route('/restaurant/dashboard')
def restaurant_dashboard():
    if 'user_id' not in session or session['role'] != 'restaurant':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Check if they have a restaurant setup
    cursor.execute("SELECT * FROM Restaurants WHERE owner_id = %s", (session['user_id'],))
    restaurant = cursor.fetchone()
    
    foods = []
    if restaurant:
        cursor.execute("SELECT * FROM Food_Items WHERE restaurant_id = %s", (restaurant['restaurant_id'],))
        foods = cursor.fetchall()
        
    cursor.close()
    conn.close()
    
    return render_template('restaurant_dashboard.html', restaurant=restaurant, foods=foods)

@app.route('/restaurant/setup', methods=['POST'])
def restaurant_setup():
    if 'user_id' not in session or session['role'] != 'restaurant':
        return redirect(url_for('login'))
        
    name = request.form['restaurant_name']
    location = request.form['location']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Restaurants (restaurant_name, owner_id, location) VALUES (%s, %s, %s)",
                   (name, session['user_id'], location))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash("Restaurant created!", "success")
    return redirect(url_for('restaurant_dashboard'))

@app.route('/restaurant/add_food', methods=['POST'])
def add_food():
    if 'user_id' not in session or session['role'] != 'restaurant':
        return redirect(url_for('login'))
        
    restaurant_id = request.form['restaurant_id']
    name = request.form['food_name']
    category = request.form['category']
    price = request.form['price']
    
    # For prototype, we'll just use a placeholder image or URL provided
    image = request.form.get('image', 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=500&q=80') 
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Food_Items (restaurant_id, food_name, category, price, image) VALUES (%s, %s, %s, %s, %s)",
                   (restaurant_id, name, category, price, image))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash("Food item added!", "success")
    return redirect(url_for('restaurant_dashboard'))

@app.route('/restaurant/update_order/<int:order_id>', methods=['POST'])
def update_order(order_id):
    if 'user_id' not in session or session['role'] != 'restaurant':
        return redirect(url_for('login'))
        
    status = request.form['status']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Orders SET order_status = %s WHERE order_id = %s", (status, order_id))
    
    # If out for delivery, assign to a random delivery partner for prototype
    if status == 'out_for_delivery':
        cursor.execute("SELECT user_id FROM Users WHERE role = 'delivery' LIMIT 1")
        dp = cursor.fetchone()
        if dp:
            cursor.execute("INSERT INTO Delivery (order_id, delivery_person_id) VALUES (%s, %s)", (order_id, dp[0]))
            
    conn.commit()
    cursor.close()
    conn.close()
    
    flash("Order status updated", "success")
    return redirect(url_for('orders'))

@app.route('/restaurant/toggle_availability/<int:food_id>')
def toggle_availability(food_id):
    if 'user_id' not in session or session['role'] != 'restaurant':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Food_Items SET is_available = NOT is_available WHERE food_id = %s", (food_id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash("Availability updated", "success")
    return redirect(url_for('restaurant_dashboard'))

@app.route('/restaurant/delete_food/<int:food_id>')
def delete_food(food_id):
    if 'user_id' not in session or session['role'] != 'restaurant':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Food_Items WHERE food_id = %s", (food_id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    flash("Item removed from menu", "warning")
    return redirect(url_for('restaurant_dashboard'))

# --- DELIVERY ROUTES ---
@app.route('/delivery/dashboard')
def delivery_dashboard():
    if 'user_id' not in session or session['role'] != 'delivery':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT d.*, o.order_status, r.restaurant_name, r.location as rest_location, u.address as user_address, u.name as user_name, u.phone
        FROM Delivery d
        JOIN Orders o ON d.order_id = o.order_id
        JOIN Restaurants r ON o.restaurant_id = r.restaurant_id
        JOIN Users u ON o.user_id = u.user_id
        WHERE d.delivery_person_id = %s
    """, (session['user_id'],))
    deliveries = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('delivery_dashboard.html', deliveries=deliveries)

@app.route('/delivery/update/<int:delivery_id>', methods=['POST'])
def update_delivery(delivery_id):
    if 'user_id' not in session or session['role'] != 'delivery':
        return redirect(url_for('login'))
        
    status = request.form['status']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Delivery SET delivery_status = %s WHERE delivery_id = %s", (status, delivery_id))
    
    if status == 'delivered':
        # Update order status as well
        cursor.execute("SELECT order_id FROM Delivery WHERE delivery_id = %s", (delivery_id,))
        order_id = cursor.fetchone()[0]
        cursor.execute("UPDATE Orders SET order_status = 'delivered' WHERE order_id = %s", (order_id,))
        
    conn.commit()
    cursor.close()
    conn.close()
    
    flash("Delivery status updated", "success")
    return redirect(url_for('delivery_dashboard'))

# --- ADMIN ROUTES ---
@app.route('/admin/dashboard')
def admin_dashboard():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT COUNT(*) as count FROM Users WHERE role='user'")
    users_count = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM Restaurants")
    restaurants_count = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM Orders")
    orders_count = cursor.fetchone()['count']
    
    cursor.execute("SELECT SUM(total_amount) as total FROM Orders WHERE payment_status='completed'")
    revenue = cursor.fetchone()['total'] or 0
    
    cursor.close()
    conn.close()
    
    return render_template('admin_dashboard.html', 
                           users_count=users_count, 
                           restaurants_count=restaurants_count, 
                           orders_count=orders_count, 
                           revenue=revenue)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
