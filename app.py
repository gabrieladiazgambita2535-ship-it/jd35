from flask import Flask, render_template, session, redirect, url_for, request, jsonify
import json

app = Flask(__name__)
app.secret_key = 'jd35-secret-key-2025'

def load_products():
    with open('products.json', 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def landing():
    cart = session.get('cart', {})
    total_items = sum(cart.values())
    return render_template('landing.html', total_items=total_items)

@app.route('/shop')
def index():
    products = load_products()
    cart = session.get('cart', {})
    total_items = sum(cart.values())
    return render_template('catalog.html', products=products, total_items=total_items)

@app.route('/add-to-cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    return jsonify({'success': True, 'cartCount': sum(cart.values())})

@app.route('/cart')
def view_cart():
    products = load_products()
    cart = session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        p = next((x for x in products if x['id'] == int(pid)), None)
        if p:
            subtotal = p['price_cop'] * qty
            items.append({'product': p, 'qty': qty, 'subtotal': subtotal})
            total += subtotal
    return render_template('cart.html', items=items, total=total, total_items=sum(cart.values()))

@app.route('/remove-from-cart/<int:product_id>', methods=['POST'])
def remove_from_cart(product_id):
    cart = session.get('cart', {})
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
        session['cart'] = cart
    return redirect(url_for('view_cart'))

if __name__ == '__main__':
    app.run(debug=True)