"""
seed_foods.py - Adds food items with prices varied by restaurant rating & quality tier
Run: python seed_foods.py
"""
import mysql.connector
import random
import os
from dotenv import load_dotenv

load_dotenv()

DB = dict(
    host=os.getenv('DB_HOST', 'localhost'),
    database=os.getenv('DB_NAME', 'food_delivery'),
    user=os.getenv('DB_USER', 'root'),
    password=os.getenv('DB_PASSWORD', '')
)

I = {
    'biryani': 'https://images.unsplash.com/photo-1563379091339-03246963d25f?w=400&q=80',
    'meals':   'https://images.unsplash.com/photo-1567337710282-00832b415979?w=400&q=80',
    'dosa':    'https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=400&q=80',
    'idly':    'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=400&q=80',
    'curry':   'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=400&q=80',
    'snack':   'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=400&q=80',
    'cake':    'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400&q=80',
    'icecream':'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80',
    'sweet':   'https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400&q=80',
    'coffee':  'https://images.unsplash.com/photo-1610878180933-123728745d23?w=400&q=80',
    'juice':   'https://images.unsplash.com/photo-1553361371-9b22f78e8b1d?w=400&q=80',
    'burger':  'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80',
    'pizza':   'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80',
    'fries':   'https://images.unsplash.com/photo-1630384060421-cb20d0e0649d?w=400&q=80',
    'fish':    'https://images.unsplash.com/photo-1519984388953-d2406bc725e1?w=400&q=80',
    'noodles': 'https://images.unsplash.com/photo-1569050467447-ce54b3bbc37d?w=400&q=80',
    'rice':    'https://images.unsplash.com/photo-1512058556646-c4da40fba323?w=400&q=80',
    'parotta': 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=400&q=80',
    'rolls':   'https://images.unsplash.com/photo-1515443961218-a51367888e4b?w=400&q=80',
    'halwa':   'https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400&q=80',
    'shake':   'https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80',
    'tea':     'https://images.unsplash.com/photo-1545231027-637d2f6210f8?w=400&q=80',
    'waffle':  'https://images.unsplash.com/photo-1562376552-0d160a2f238d?w=400&q=80',
    'chips':   'https://images.unsplash.com/photo-1621447504864-d8686e12698c?w=400&q=80',
}

# Base prices (rupees) — multiplied per restaurant tier
FOODS = [
    # BIRYANI
    ('Chicken Biryani',                'Main Course', 220, 'biryani'),
    ('Chicken Hyderabad Biryani',      'Main Course', 260, 'biryani'),
    ('Chicken Dum Biryani',            'Main Course', 270, 'biryani'),
    ('Chicken Boneless Biryani',       'Main Course', 280, 'biryani'),
    ('Chicken Tikka Biryani',          'Main Course', 290, 'biryani'),
    ('Chicken Chettinad Biryani',      'Main Course', 275, 'biryani'),
    ('Chicken Ambur Star Biryani',     'Main Course', 250, 'biryani'),
    ('Chicken Dindigul Biryani',       'Main Course', 255, 'biryani'),
    ('Chicken Lucknowi Biryani',       'Main Course', 270, 'biryani'),
    ('Chicken Kolkata Biryani',        'Main Course', 260, 'biryani'),
    ('Mutton Biryani',                 'Main Course', 320, 'biryani'),
    ('Mutton Dum Biryani',             'Main Course', 350, 'biryani'),
    ('Mutton Hyderabad Biryani',       'Main Course', 360, 'biryani'),
    ('Mutton Chettinad Biryani',       'Main Course', 340, 'biryani'),
    ('Mutton Dindigul Biryani',        'Main Course', 320, 'biryani'),
    ('Veg Biryani',                    'Main Course', 160, 'biryani'),
    ('Veg Dum Biryani',                'Main Course', 180, 'biryani'),
    ('Paneer Biryani',                 'Main Course', 200, 'biryani'),
    ('Mushroom Biryani',               'Main Course', 190, 'biryani'),
    ('Egg Biryani',                    'Main Course', 200, 'biryani'),
    ('Prawn Biryani',                  'Main Course', 320, 'biryani'),
    ('Fish Biryani',                   'Main Course', 300, 'biryani'),
    # DOSA
    ('Plain Dosa',                     'Main Course',  60, 'dosa'),
    ('Masala Dosa',                    'Main Course',  80, 'dosa'),
    ('Rava Dosa',                      'Main Course',  90, 'dosa'),
    ('Rava Masala Dosa',               'Main Course', 100, 'dosa'),
    ('Onion Dosa',                     'Main Course',  75, 'dosa'),
    ('Onion Masala Dosa',              'Main Course',  90, 'dosa'),
    ('Cheese Dosa',                    'Main Course', 110, 'dosa'),
    ('Paneer Dosa',                    'Main Course', 120, 'dosa'),
    ('Egg Dosa',                       'Main Course', 100, 'dosa'),
    ('Chicken Kari Dosa',              'Main Course', 160, 'dosa'),
    ('Mutton Kari Dosa',               'Main Course', 190, 'dosa'),
    ('Set Dosa (3 pcs)',               'Main Course',  90, 'dosa'),
    ('Uttapam',                        'Main Course',  90, 'dosa'),
    ('Pesarattu Dosa',                 'Main Course',  85, 'dosa'),
    ('Neer Dosa',                      'Main Course',  70, 'dosa'),
    # IDLY
    ('Idly (2 pcs)',                   'Main Course',  50, 'idly'),
    ('Mini Idly (12 pcs)',             'Main Course',  80, 'idly'),
    ('Ghee Idly (2 pcs)',              'Main Course',  70, 'idly'),
    ('Sambar Idly',                    'Main Course',  80, 'idly'),
    ('Rava Idly (2 pcs)',              'Main Course',  70, 'idly'),
    ('Kanchipuram Idly (2 pcs)',       'Main Course',  75, 'idly'),
    ('Tiffin Idly with Podi',          'Main Course',  65, 'idly'),
    # RICE
    ('Sambar Rice',                    'Main Course',  80, 'meals'),
    ('Curd Rice',                      'Main Course',  70, 'meals'),
    ('Rasam Rice',                     'Main Course',  60, 'meals'),
    ('Lemon Rice',                     'Main Course',  70, 'rice'),
    ('Tamarind Rice (Puliyodarai)',     'Main Course',  75, 'rice'),
    ('Coconut Rice',                   'Main Course',  75, 'rice'),
    ('Tomato Rice',                    'Main Course',  75, 'rice'),
    ('Ghee Rice',                      'Main Course', 100, 'rice'),
    ('Veg Fried Rice',                 'Main Course', 150, 'rice'),
    ('Chicken Fried Rice',             'Main Course', 200, 'rice'),
    ('Egg Fried Rice',                 'Main Course', 180, 'rice'),
    ('Schezwan Fried Rice',            'Main Course', 180, 'rice'),
    # CURRY
    ('Butter Chicken',                 'Main Course', 280, 'curry'),
    ('Chicken Tikka Masala',           'Main Course', 290, 'curry'),
    ('Chicken Chettinad Curry',        'Main Course', 270, 'curry'),
    ('Chicken Pepper Fry',             'Main Course', 260, 'curry'),
    ('Chicken Kuzhambu',               'Main Course', 250, 'curry'),
    ('Mutton Kuzhambu',                'Main Course', 320, 'curry'),
    ('Paneer Butter Masala',           'Main Course', 250, 'curry'),
    ('Paneer Tikka Masala',            'Main Course', 260, 'curry'),
    ('Dal Makhani',                    'Main Course', 200, 'curry'),
    ('Palak Paneer',                   'Main Course', 230, 'curry'),
    ('Fish Curry',                     'Main Course', 260, 'fish'),
    ('Prawn Masala',                   'Main Course', 320, 'fish'),
    ('Crab Curry',                     'Main Course', 380, 'fish'),
    # PAROTTA / BREAD
    ('Parotta (2 pcs)',                'Main Course',  60, 'parotta'),
    ('Parotta with Salna',             'Main Course',  90, 'parotta'),
    ('Parotta with Chicken Salna',     'Main Course', 130, 'parotta'),
    ('Parotta with Mutton Salna',      'Main Course', 160, 'parotta'),
    ('Parotta with Egg Curry',         'Main Course', 120, 'parotta'),
    ('Kerala Parotta (2 pcs)',         'Main Course',  80, 'parotta'),
    ('Butter Naan',                    'Main Course',  70, 'parotta'),
    ('Garlic Naan',                    'Main Course',  80, 'parotta'),
    # NOODLES
    ('Veg Noodles',                    'Main Course', 150, 'noodles'),
    ('Chicken Noodles',                'Main Course', 200, 'noodles'),
    ('Egg Noodles',                    'Main Course', 180, 'noodles'),
    ('Schezwan Noodles',               'Main Course', 180, 'noodles'),
    ('Hakka Noodles (Veg)',            'Main Course', 160, 'noodles'),
    ('Hakka Noodles (Chicken)',        'Main Course', 210, 'noodles'),
    # MEALS
    ('Full Veg Meals',                 'Main Course', 120, 'meals'),
    ('Full Non-Veg Meals',             'Main Course', 180, 'meals'),
    ('Pongal with Sambar & Chutney',   'Main Course',  70, 'idly'),
    ('Upma',                           'Main Course',  55, 'idly'),
    ('Puri (3 pcs) with Masala',       'Main Course',  80, 'idly'),
    ('Appam (2 pcs) with Coconut Milk','Main Course',  90, 'idly'),
    ('Idiappam (2 pcs) with Curry',    'Main Course',  90, 'idly'),
    # STARTERS
    ('Vada (2 pcs)',                   'Starter',      45, 'idly'),
    ('Masala Vada (2 pcs)',            'Starter',      55, 'idly'),
    ('Samosa (2 pcs)',                 'Starter',      60, 'snack'),
    ('Onion Bajji (4 pcs)',            'Starter',      40, 'snack'),
    ('Bread Bajji (2 pcs)',            'Starter',      35, 'snack'),
    ('Mirchi Bajji (2 pcs)',           'Starter',      50, 'snack'),
    ('Spring Rolls (4 pcs)',           'Starter',     120, 'rolls'),
    ('French Fries',                   'Starter',     120, 'fries'),
    ('Masala Fries',                   'Starter',     130, 'fries'),
    ('Garlic Bread',                   'Starter',     120, 'fries'),
    ('Cheese Garlic Bread',            'Starter',     150, 'fries'),
    ('Fish Fry (2 pcs)',               'Starter',     160, 'fish'),
    ('Prawn Fry (4 pcs)',              'Starter',     200, 'fish'),
    ('Chicken 65 (Dry)',               'Starter',     220, 'curry'),
    ('Chicken Lollipop (4 pcs)',       'Starter',     240, 'curry'),
    ('Chicken Tikka (4 pcs)',          'Starter',     260, 'curry'),
    ('Paneer 65',                      'Starter',     200, 'curry'),
    ('Paneer Tikka (4 pcs)',           'Starter',     230, 'curry'),
    ('Gobi 65',                        'Starter',     160, 'curry'),
    ('Egg Puff',                       'Starter',      30, 'snack'),
    ('Vegetable Puff',                 'Starter',      25, 'snack'),
    # SNACKS
    ('Murukku (200g)',                 'Snacks',       50, 'snack'),
    ('Murukku (500g)',                 'Snacks',      110, 'snack'),
    ('Banana Chips (200g)',            'Snacks',       60, 'chips'),
    ('Banana Chips (500g)',            'Snacks',      130, 'chips'),
    ('Mixture (200g)',                 'Snacks',       55, 'snack'),
    ('Kara Boondhi (200g)',            'Snacks',       50, 'snack'),
    ('Ribbon Pakoda (200g)',           'Snacks',       55, 'snack'),
    ('Thattai (200g)',                 'Snacks',       50, 'snack'),
    ('Seedai (200g)',                  'Snacks',       60, 'snack'),
    ('Kadalai Mittai (200g)',          'Snacks',       60, 'snack'),
    ('Popcorn (Small)',                'Snacks',       50, 'snack'),
    ('Popcorn (Large)',                'Snacks',       80, 'snack'),
    ('Biscuit Pack (Assorted)',        'Snacks',       40, 'snack'),
    # DESSERTS
    ('Chocolate Cake (slice)',         'Dessert',     120, 'cake'),
    ('Vanilla Cake (slice)',           'Dessert',     100, 'cake'),
    ('Black Forest Cake (slice)',      'Dessert',     140, 'cake'),
    ('Red Velvet Cake (slice)',        'Dessert',     150, 'cake'),
    ('Blueberry Cheesecake',          'Dessert',     200, 'cake'),
    ('Belgian Waffle',                 'Dessert',     200, 'waffle'),
    ('Chocolate Waffle',               'Dessert',     220, 'waffle'),
    ('Chocolate Lava Cake',           'Dessert',     180, 'cake'),
    ('Brownie',                        'Dessert',     120, 'cake'),
    ('Brownie with Ice Cream',        'Dessert',     180, 'cake'),
    ('Ice Cream Sundae (Chocolate)',  'Dessert',     150, 'icecream'),
    ('Ice Cream Sundae (Vanilla)',    'Dessert',     130, 'icecream'),
    ('Ice Cream (2 scoops)',          'Dessert',     120, 'icecream'),
    ('Kulfi',                          'Dessert',      80, 'icecream'),
    ('Mango Kulfi',                    'Dessert',      90, 'icecream'),
    ('Wheat Halwa (250g)',             'Dessert',     150, 'halwa'),
    ('Carrot Halwa',                   'Dessert',     130, 'halwa'),
    ('Mysore Pak (250g)',              'Dessert',     120, 'sweet'),
    ('Adhirasam (4 pcs)',              'Dessert',      80, 'sweet'),
    ('Motichoor Ladoo (250g)',         'Dessert',     140, 'sweet'),
    ('Kaju Katli (250g)',              'Dessert',     280, 'sweet'),
    ('Gulab Jamun (4 pcs)',            'Dessert',      90, 'sweet'),
    ('Rasgulla (4 pcs)',               'Dessert',      90, 'sweet'),
    ('Payasam (Semiya)',               'Dessert',      70, 'sweet'),
    ('Sakkarai Pongal',                'Dessert',      70, 'sweet'),
    ('Palkova (250g)',                 'Dessert',     150, 'sweet'),
    ('Jalebi (4 pcs)',                 'Dessert',      60, 'sweet'),
    # BEVERAGES
    ('Filter Coffee',                  'Beverage',     30, 'coffee'),
    ('Strong Filter Coffee',           'Beverage',     40, 'coffee'),
    ('Cold Coffee',                    'Beverage',     80, 'coffee'),
    ('Cold Coffee with Ice Cream',    'Beverage',    120, 'coffee'),
    ('Cappuccino',                     'Beverage',     90, 'coffee'),
    ('Latte',                          'Beverage',     90, 'coffee'),
    ('Masala Tea',                     'Beverage',     25, 'tea'),
    ('Ginger Tea',                     'Beverage',     25, 'tea'),
    ('Green Tea',                      'Beverage',     60, 'tea'),
    ('Mango Lassi',                    'Beverage',     80, 'juice'),
    ('Sweet Lassi',                    'Beverage',     70, 'juice'),
    ('Rose Milk',                      'Beverage',     50, 'juice'),
    ('Badam Milk',                     'Beverage',     70, 'juice'),
    ('Jigarthanda',                    'Beverage',     70, 'icecream'),
    ('Mango Juice',                    'Beverage',     70, 'juice'),
    ('Orange Juice',                   'Beverage',     70, 'juice'),
    ('Mixed Fruit Juice',              'Beverage',     80, 'juice'),
    ('Coconut Water',                  'Beverage',     40, 'juice'),
    ('Lemon Juice',                    'Beverage',     40, 'juice'),
    ('Buttermilk (Mor)',               'Beverage',     20, 'juice'),
    ('Nannari Sherbet',                'Beverage',     40, 'juice'),
    ('Chocolate Milkshake',            'Beverage',    130, 'shake'),
    ('Vanilla Milkshake',              'Beverage',    120, 'shake'),
    ('Mango Milkshake',                'Beverage',    130, 'shake'),
    ('Hot Chocolate',                  'Beverage',    120, 'shake'),
    ('Cola (500ml)',                   'Beverage',     40, 'juice'),
    # FAST FOOD
    ('Classic Burger',                 'Fast Food',   180, 'burger'),
    ('Chicken Burger',                 'Fast Food',   220, 'burger'),
    ('Crispy Chicken Burger',          'Fast Food',   230, 'burger'),
    ('Spicy Chicken Burger',           'Fast Food',   240, 'burger'),
    ('Double Patty Chicken Burger',    'Fast Food',   280, 'burger'),
    ('Paneer Burger',                  'Fast Food',   200, 'burger'),
    ('Veggie Burger',                  'Fast Food',   160, 'burger'),
    ('Cheese Burger',                  'Fast Food',   220, 'burger'),
    ('BBQ Burger',                     'Fast Food',   250, 'burger'),
    ('Margherita Pizza (Regular)',     'Fast Food',   250, 'pizza'),
    ('Margherita Pizza (Large)',       'Fast Food',   380, 'pizza'),
    ('Pepperoni Pizza (Regular)',      'Fast Food',   320, 'pizza'),
    ('BBQ Chicken Pizza',              'Fast Food',   350, 'pizza'),
    ('Chicken Tikka Pizza',            'Fast Food',   360, 'pizza'),
    ('Paneer Pizza',                   'Fast Food',   300, 'pizza'),
    ('Veggie Supreme Pizza',           'Fast Food',   290, 'pizza'),
    ('Cheese Burst Pizza',             'Fast Food',   380, 'pizza'),
    ('French Fries (Small)',           'Fast Food',    80, 'fries'),
    ('French Fries (Large)',           'Fast Food',   130, 'fries'),
    ('Cheese Fries',                   'Fast Food',   160, 'fries'),
]

# Price multiplier based on restaurant rating
def get_multiplier(rating):
    """
    4.9 - 5.0  → Premium  (1.35x)  -- top quality, highest price
    4.7 - 4.8  → High     (1.20x)
    4.5 - 4.6  → Good     (1.10x)
    4.2 - 4.4  → Standard (1.00x)  -- base price
    < 4.2      → Budget   (0.88x)  -- budget, lower price
    """
    if rating >= 4.9:
        return 1.35
    elif rating >= 4.7:
        return 1.20
    elif rating >= 4.5:
        return 1.10
    elif rating >= 4.2:
        return 1.00
    else:
        return 0.88

def apply_price(base, multiplier):
    """Apply multiplier + small random variation (±5%), round to nearest 5."""
    variation = random.uniform(0.95, 1.05)
    raw = base * multiplier * variation
    return int(round(raw / 5.0) * 5)   # round to nearest ₹5

def run():
    random.seed(42)  # reproducible
    conn = mysql.connector.connect(**DB)
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT restaurant_id, restaurant_name, rating FROM Restaurants")
    restaurants = cur.fetchall()

    if not restaurants:
        print("[ERROR] No restaurants found.")
        cur.close(); conn.close(); return

    print(f"Updating {len(FOODS)} food items across {len(restaurants)} restaurants with rating-based pricing...\n")

    total = 0
    for rest in restaurants:
        rid   = rest['restaurant_id']
        rname = rest['restaurant_name']
        rating = float(rest['rating']) if rest['rating'] else 4.0
        mult   = get_multiplier(rating)

        tier_label = (
            "Premium" if mult >= 1.30 else
            "High"    if mult >= 1.18 else
            "Good"    if mult >= 1.08 else
            "Standard"if mult >= 0.98 else "Budget"
        )

        cur.execute("DELETE FROM Food_Items WHERE restaurant_id = %s", (rid,))
        conn.commit()

        for food_name, category, base_price, img_key in FOODS:
            price = apply_price(base_price, mult)
            cur.execute(
                "INSERT INTO Food_Items (restaurant_id, food_name, category, price, image) "
                "VALUES (%s,%s,%s,%s,%s)",
                (rid, food_name, category, price, I[img_key])
            )
            total += 1

        conn.commit()
        print(f"  [OK] {rname:<35} Rating: {rating}  Tier: {tier_label} ({mult:.2f}x)")

    cur.close(); conn.close()
    print(f"\n[DONE] {total} items updated with rating-based prices.")
    print("\nPrice tiers:")
    print("  Rating >= 4.9  =>  Premium  (1.35x base price)")
    print("  Rating >= 4.7  =>  High     (1.20x base price)")
    print("  Rating >= 4.5  =>  Good     (1.10x base price)")
    print("  Rating >= 4.2  =>  Standard (1.00x base price)")
    print("  Rating <  4.2  =>  Budget   (0.88x base price)")

if __name__ == '__main__':
    run()
