
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "miniso_secret_key"

products = [
    {
        "id": 1,
        "name": "Cute Teddy Bear",
        "price": 499,
        "category": "Toys",
        "image": "https://images.unsplash.com/photo-1559454403-b8fb88521f11?w=400"
    },
    {
        "id": 2,
        "name": "Pink Handbag",
        "price": 799,
        "category": "Bags",
        "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=400"
    },
    {
        "id": 3,
        "name": "Beauty Products",
        "price": 399,
        "category": "Beauty",
        "image": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400"
    },
    {
        "id": 4,
        "name": "Water Bottle",
        "price": 299,
        "category": "Lifestyle",
        "image": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400"
    },
    {
        "id": 5,
        "name": "Plush Toy",
        "price": 599,
        "category": "Toys",
        "image": "https://images.unsplash.com/photo-1559454403-b8fb88521f11?w=400"
    },
    {
        "id": 6,
        "name": "Fashion Wallet",
        "price": 349,
        "category": "Accessories",
        "image": "https://images.unsplash.com/photo-1627123424574-724758594e93?w=400"
    },
    {
        "id": 7,
        "name": "Cute Hair Clips",
        "price": 149,
        "category": "Accessories",
        "image": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400"
    },
    {
        "id": 8,
        "name": "Stylish Sunglasses",
        "price": 299,
        "category": "Fashion",
        "image": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400"
    },
    {
        "id": 9,
        "name": "Beautiful Perfume",
        "price": 499,
        "category": "Beauty",
        "image": "https://images.unsplash.com/photo-1541643600914-78b084683601?w=400"
    },
    {
        "id": 10,
        "name": "Cute Notebook",
        "price": 199,
        "category": "Stationery",
        "image": "https://images.unsplash.com/photo-1531346878377-a5be20888e57?w=400"
    },
    {
        "id": 11,
        "name": "Wireless Headphones",
        "price": 999,
        "category": "Electronics",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400"
    },
    {
        "id": 12,
        "name": "Cute Coffee Mug",
        "price": 249,
        "category": "Home Decor",
        "image": "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=400"
    },
    {
        "id": 13,
        "name": "Mini Backpack",
        "price": 699,
        "category": "Bags",
        "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400"
    },
    {
        "id": 14,
        "name": "Decorative Lamp",
        "price": 549,
        "category": "Home Decor",
        "image": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400"
    },
    {
        "id": 15,
        "name": "Travel Pouch",
        "price": 299,
        "category": "Accessories",
        "image": "https://images.unsplash.com/photo-1590874103328-eac38a683ce7?w=400"
    },
    {
        "id": 16,
        "name": "Cute Slippers",
        "price": 399,
        "category": "Fashion",
        "image": "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=400"
    }

]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/products")
def show_products():
    search = request.args.get("search", "").lower()
    filtered = [p for p in products if search in p["name"].lower()
                or search in p["category"].lower()]
    return render_template("products.html", products=filtered)

@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    for product in products:
        quantity = session.get("cart", {}).get(str(product["id"]), 0)
        if quantity:
            item = product.copy()
            item["quantity"] = quantity
            item["subtotal"] = quantity * product["price"]
            total += item["subtotal"]
            cart_items.append(item)

    return render_template("cart.html",
                           cart_items=cart_items, total=total)

@app.route("/remove/<int:product_id>")
def remove(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart
    return redirect(url_for("cart"))

if __name__ == "__main__":
    app.run(debug=True)
