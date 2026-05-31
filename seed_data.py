import mysql.connector
from werkzeug.security import generate_password_hash

DB = dict(host='localhost', database='food_delivery', user='root', password='Your_Password')

IMG = {
    'biryani':  'https://images.unsplash.com/photo-1563379091339-03246963d25f?w=400&q=80',
    'meals':    'https://images.unsplash.com/photo-1567337710282-00832b415979?w=400&q=80',
    'dosa':     'https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=400&q=80',
    'idly':     'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=400&q=80',
    'curry':    'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=400&q=80',
    'snack':    'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=400&q=80',
    'cake':     'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400&q=80',
    'icecream': 'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80',
    'sweet':    'https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400&q=80',
    'coffee':   'https://images.unsplash.com/photo-1610878180933-123728745d23?w=400&q=80',
    'juice':    'https://images.unsplash.com/photo-1553361371-9b22f78e8b1d?w=400&q=80',
    'burger':   'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80',
    'pizza':    'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80',
    'fries':    'https://images.unsplash.com/photo-1630384060421-cb20d0e0649d?w=400&q=80',
    'fish':     'https://images.unsplash.com/photo-1519984388953-d2406bc725e1?w=400&q=80',
    'noodles':  'https://images.unsplash.com/photo-1569050467447-ce54b3bbc37d?w=400&q=80',
    'waffle':   'https://images.unsplash.com/photo-1562376552-0d160a2f238d?w=400&q=80',
    'chips':    'https://images.unsplash.com/photo-1621447504864-d8686e12698c?w=400&q=80',
    'tea':      'https://images.unsplash.com/photo-1545231027-637d2f6210f8?w=400&q=80',
    'shake':    'https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80',
    'rice':     'https://images.unsplash.com/photo-1512058556646-c4da40fba323?w=400&q=80',
    'parotta':  'https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=400&q=80',
    'rolls':    'https://images.unsplash.com/photo-1515443961218-a51367888e4b?w=400&q=80',
    'halwa':    'https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400&q=80',
}

# (food_name, category, price, img_key)
COMMON_ITEMS = [
    # Main Course
    ('Veg Biryani',            'Main Course', 180, 'biryani'),
    ('Chicken Biryani',        'Main Course', 220, 'biryani'),
    ('Mutton Biryani',         'Main Course', 280, 'biryani'),
    ('Full Meals (Veg)',       'Main Course', 120, 'meals'),
    ('Full Meals (Non-Veg)',   'Main Course', 180, 'meals'),
    ('Sambar Rice',            'Main Course',  80, 'meals'),
    ('Curd Rice',              'Main Course',  70, 'meals'),
    ('Lemon Rice',             'Main Course',  70, 'rice'),
    ('Tamarind Rice',          'Main Course',  75, 'rice'),
    ('Rasam Rice',             'Main Course',  60, 'meals'),
    ('Fried Rice (Veg)',       'Main Course', 160, 'rice'),
    ('Fried Rice (Chicken)',   'Main Course', 200, 'rice'),
    ('Butter Chicken',         'Main Course', 280, 'curry'),
    ('Paneer Tikka Masala',    'Main Course', 250, 'curry'),
    ('Fish Curry with Rice',   'Main Course', 200, 'fish'),
    ('Prawn Masala',           'Main Course', 280, 'fish'),
    ('Plain Dosa',             'Main Course',  60, 'dosa'),
    ('Masala Dosa',            'Main Course',  80, 'dosa'),
    ('Rava Dosa',              'Main Course',  90, 'dosa'),
    ('Idly (2 pcs)',           'Main Course',  50, 'idly'),
    ('Mini Idly (12 pcs)',     'Main Course',  80, 'idly'),
    ('Pongal',                 'Main Course',  70, 'meals'),
    ('Upma',                   'Main Course',  55, 'meals'),
    ('Parotta (2 pcs)',        'Main Course',  80, 'parotta'),
    ('Parotta with Salna',     'Main Course', 100, 'parotta'),
    ('Chicken Noodles',        'Main Course', 180, 'noodles'),
    ('Veg Noodles',            'Main Course', 150, 'noodles'),
    ('Kung Pao Chicken',       'Main Course', 250, 'noodles'),
    # Starters
    ('Vada (2 pcs)',           'Starter',      45, 'idly'),
    ('Samosa (2 pcs)',         'Starter',      60, 'snack'),
    ('Onion Bajji (4 pcs)',    'Starter',      40, 'snack'),
    ('Bread Bajji (2 pcs)',    'Starter',      35, 'snack'),
    ('Spring Rolls (4 pcs)',   'Starter',     120, 'rolls'),
    ('French Fries',           'Starter',     120, 'fries'),
    ('Garlic Bread',           'Starter',     120, 'fries'),
    ('Fish Fry (2 pcs)',       'Starter',     160, 'fish'),
    ('Chicken 65',             'Starter',     200, 'curry'),
    ('Paneer 65',              'Starter',     180, 'curry'),
    ('Sundal',                 'Starter',      40, 'snack'),
    # Snacks
    ('Murukku (200g)',         'Snacks',       50, 'snack'),
    ('Banana Chips (200g)',    'Snacks',       60, 'chips'),
    ('Mixture (200g)',         'Snacks',       55, 'snack'),
    ('Kara Boondhi (200g)',    'Snacks',       50, 'snack'),
    ('Ribbon Pakoda (200g)',   'Snacks',       55, 'snack'),
    ('Thattai (200g)',         'Snacks',       50, 'snack'),
    ('Seedai (200g)',          'Snacks',       60, 'snack'),
    ('Biscuits Pack',          'Snacks',       40, 'snack'),
    ('Kadalai Mittai (200g)', 'Snacks',        60, 'snack'),
    # Desserts
    ('Chocolate Cake (slice)', 'Dessert',     120, 'cake'),
    ('Ice Cream Sundae',       'Dessert',     150, 'icecream'),
    ('Belgian Waffle',         'Dessert',     200, 'waffle'),
    ('Chocolate Lava Cake',    'Dessert',     180, 'cake'),
    ('Cheesecake Slice',       'Dessert',     200, 'cake'),
    ('Wheat Halwa (250g)',     'Dessert',     150, 'halwa'),
    ('Mysore Pak (250g)',      'Dessert',     120, 'sweet'),
    ('Adhirasam (4 pcs)',      'Dessert',      80, 'sweet'),
    ('Ladoo (4 pcs)',          'Dessert',     100, 'sweet'),
    ('Kaju Katli (250g)',      'Dessert',     280, 'sweet'),
    ('Payasam',                'Dessert',      70, 'sweet'),
    ('Sakkarai Pongal',        'Dessert',      70, 'sweet'),
    ('Palkova (250g)',         'Dessert',     150, 'sweet'),
    # Beverages
    ('Filter Coffee',          'Beverage',     30, 'coffee'),
    ('Masala Tea',             'Beverage',     25, 'tea'),
    ('Mango Lassi',            'Beverage',     80, 'juice'),
    ('Jigarthanda',            'Beverage',     70, 'icecream'),
    ('Coconut Water',          'Beverage',     30, 'juice'),
    ('Lemon Juice',            'Beverage',     40, 'juice'),
    ('Buttermilk (Mor)',       'Beverage',     20, 'juice'),
    ('Chocolate Milkshake',    'Beverage',     130,'shake'),
    ('Hot Chocolate',          'Beverage',     120,'shake'),
    ('Green Tea',              'Beverage',      60,'tea'),
    ('Nannari Sherbet',        'Beverage',      40,'juice'),
    ('Cola (500ml)',           'Beverage',      40,'juice'),
    # Fast Food
    ('Classic Burger',         'Fast Food',   180, 'burger'),
    ('Chicken Burger',         'Fast Food',   220, 'burger'),
    ('Veggie Burger',          'Fast Food',   160, 'burger'),
    ('Margherita Pizza',       'Fast Food',   280, 'pizza'),
    ('Pepperoni Pizza',        'Fast Food',   350, 'pizza'),
    ('BBQ Chicken Pizza',      'Fast Food',   380, 'pizza'),
]

def run():
    conn = mysql.connector.connect(**DB)
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT restaurant_id, restaurant_name FROM Restaurants")
    restaurants = cur.fetchall()

    if not restaurants:
        print("[ERROR] No restaurants found. Run init_db.py and seed restaurants first.")
        cur.close(); conn.close(); return

    print(f"Found {len(restaurants)} restaurants. Adding dishes to each...\n")

    total = 0
    for rest in restaurants:
        rid = rest['restaurant_id']
        rname = rest['restaurant_name']

        # Clear existing items for this restaurant to avoid duplicates
        cur.execute("DELETE FROM Food_Items WHERE restaurant_id = %s", (rid,))
        conn.commit()

        for food_name, category, price, img_key in COMMON_ITEMS:
            img_url = IMG[img_key]
            cur.execute(
                "INSERT INTO Food_Items (restaurant_id, food_name, category, price, image) "
                "VALUES (%s, %s, %s, %s, %s)",
                (rid, food_name, category, price, img_url)
            )
            total += 1

        conn.commit()
        print(f"  [OK] {rname} - {len(COMMON_ITEMS)} items added")

    cur.close()
    conn.close()
    print(f"\n[DONE] {total} food items inserted across {len(restaurants)} restaurants.")

if __name__ == '__main__':
    run()
