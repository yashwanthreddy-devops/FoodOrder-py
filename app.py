from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "replace-this-with-a-secure-secret-key"

MENU = [
    {"id": 1, "name": "Margherita Pizza", "description": "Classic cheese and tomato pizza", "price": 249, "category": "Pizza", "emoji": "🍕"},
    {"id": 2, "name": "Veg Burger", "description": "Crispy veggie patty with fresh lettuce", "price": 129, "category": "Burgers", "emoji": "🍔"},
    {"id": 3, "name": "Chicken Burger", "description": "Grilled chicken with house sauce", "price": 179, "category": "Burgers", "emoji": "🍔"},
    {"id": 4, "name": "Paneer Biryani", "description": "Aromatic basmati rice with paneer", "price": 219, "category": "Rice", "emoji": "🍛"},
    {"id": 5, "name": "Chicken Biryani", "description": "Traditional chicken dum biryani", "price": 269, "category": "Rice", "emoji": "🍛"},
    {"id": 6, "name": "Chocolate Brownie", "description": "Warm chocolate brownie", "price": 99, "category": "Desserts", "emoji": "🍫"},
]

def get_cart():
    return session.setdefault("cart", {})

@app.route("/")
def index():
    cart = get_cart()
    cart_count = sum(int(qty) for qty in cart.values())
    return render_template("index.html", menu=MENU, cart_count=cart_count)

@app.post("/add/<int:item_id>")
def add_to_cart(item_id):
    if not any(item["id"] == item_id for item in MENU):
        flash("That menu item was not found.")
        return redirect(url_for("index"))
    cart = get_cart()
    cart[str(item_id)] = int(cart.get(str(item_id), 0)) + 1
    session["cart"] = cart
    flash("Item added to your cart.")
    return redirect(url_for("index"))

@app.route("/cart")
def cart():
    cart_data = []
    total = 0
    cart = get_cart()
    for item in MENU:
        quantity = int(cart.get(str(item["id"]), 0))
        if quantity:
            subtotal = item["price"] * quantity
            cart_data.append({**item, "quantity": quantity, "subtotal": subtotal})
            total += subtotal
    return render_template("cart.html", cart_items=cart_data, total=total)

@app.post("/update-cart")
def update_cart():
    cart = get_cart()
    for item in MENU:
        key = str(item["id"])
        try:
            quantity = int(request.form.get(key, 0))
        except (TypeError, ValueError):
            quantity = 0
        if quantity > 0:
            cart[key] = min(quantity, 99)
        else:
            cart.pop(key, None)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    cart_items = []
    total = 0
    cart = get_cart()
    for item in MENU:
        quantity = int(cart.get(str(item["id"]), 0))
        if quantity:
            subtotal = item["price"] * quantity
            cart_items.append({**item, "quantity": quantity, "subtotal": subtotal})
            total += subtotal

    if not cart_items:
        flash("Your cart is empty.")
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()
        phone = request.form.get("phone", "").strip()
        if not name or not address or not phone:
            flash("Please complete all delivery details.")
            return render_template("checkout.html", cart_items=cart_items, total=total)
        session["cart"] = {}
        return render_template("success.html", name=name, total=total)

    return render_template("checkout.html", cart_items=cart_items, total=total)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
