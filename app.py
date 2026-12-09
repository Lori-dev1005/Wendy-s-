import urllib.parse
import uuid
from flask import Flask, render_template, request, redirect, url_for, session, flash
from model import Product, ShoppingCart, Order

app = Flask(__name__)
app.secret_key = "wendys_mayo_secret_key"  
NUMERO_WHATSAPP = "23057344195"

CATALOG = {
    "mayo_classique": Product("mayo_classique", "La Classique Lakaz", 250, "400g", "🥚", "Douce, riche et ultra crémeuse. L'indispensable pour les sandwichs et salades.", available=True, stock=15),
    "mayo_piment": Product("mayo_piment", "La Mazavaroo / Piment", 275, "400g", "🌶️", "Relevée au vrai piment mauricien. Idéale avec des frites, burgers et boulettes.", available=False, stock=0),
    "mayo_citron": Product("mayo_citron", "Ail & Limon (Citron Vert)", 200, "400g", "🍋", "Une touche fraîche et parfumée, parfaite pour accompagner poissons et fruits de mer.", available=False, stock=0),
    "gajak_cateless": Product("gajak_cateless", "Cateless", 100, "100g", "🍕", "Une bouchée extraordinaire", available=False, stock=0),
    "gajak_poulet": Product("gajak_poulet", "Poulet Croustillant", 300, "6 pièces", "🍗", "Une bouchée extraordinaire", available=False, stock=0),
    "gajak_gyoza": Product("gajak_gyoza", "Gyoza", 250, "6 pièces", "🥟", "Une bouchée extraordinaire", available=False, stock=0),
}

@app.route("/")
def index():
    cart = ShoppingCart(session.get("cart"))
    cart_items = cart.get_detailed_items(CATALOG)
    cart_total = cart.get_total_price(CATALOG)
    return render_template("index.html", products=CATALOG.values(), cart_items=cart_items, cart_total=cart_total)

@app.route("/histoire")
def histoire():
    return render_template("histoire.html")

@app.route("/gajak")
def gajak():
    return render_template("gajak.html")

@app.route("/cart/add/<product_id>", methods=["POST"])
def add_to_cart(product_id):
    product = CATALOG.get(product_id)
    cart = ShoppingCart(session.get("cart"))
    if product:
        try:
            cart.add_product(product, 1)
            session["cart"] = cart.items
        except ValueError as e:
            flash(str(e))
    return redirect(url_for("index") + "#commander-formulaire")

@app.route("/cart/remove/<product_id>", methods=["POST"])
def remove_from_cart(product_id):
    cart = ShoppingCart(session.get("cart"))
    cart.remove_product(product_id, 1)
    session["cart"] = cart.items
    return redirect(url_for("index") + "#commander-formulaire")

@app.route("/commander", methods=["POST"])
def commander():
    nom = request.form.get("nom")
    cart = ShoppingCart(session.get("cart"))

    if not cart.items:
        return redirect(url_for("index") + "#commander-formulaire")

    order_id = f"ORD-{uuid.uuid4().hex[:5].upper()}"
    order = Order(order_id=order_id, customer_name=nom, cart=cart)
    total = cart.get_total_price(CATALOG)

    lines = [
        "Bonjour Wendy's Mayo ! 🇲🇺",
        f"*Commande #{order.order_id}*",
        f"*Client :* {nom}\n"
    ]
    for item in cart.get_detailed_items(CATALOG):
        p = item["product"]
        lines.append(f"• {item['quantity']}x {p['name']} ({p['unit']}) = Rs {item['subtotal']}")
    lines.append(f"\n*Total estimé : Rs {total}*")

    order.complete_order(CATALOG)
    session.pop("cart", None)

    message_encode = urllib.parse.quote("\n".join(lines))
    lien_whatsapp = f"https://wa.me/{NUMERO_WHATSAPP}?text={message_encode}"

    return redirect(lien_whatsapp)

if __name__ == "__main__":
    app.run(debug=True)
