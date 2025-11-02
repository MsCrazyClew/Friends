import os
from models3 import db, Friends
from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)

app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.instance_path, 'friend.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


os.makedirs(app.instance_path, exist_ok=True)
db.init_app(app)

_initialized = False

@app.before_request
def init_app():
    global _initialized
    if 'cart' not in session:
        session['cart'] = []


    if not _initialized:
        with app.app_context():
            db.create_all()
            if Friends.query.count() == 0:
                demo_friends = [
                    Friends(firstN="Amelia", lastN="Gilimzyanova", age=14),
                    Friends(firstN="Diana", lastN="Safina", age=14),
                    Friends(firstN="Bakhtiyar", lastN="Nasibullin", age=14),
                    Friends(firstN="German", lastN="Sagadeev", age=14),
                    Friends(firstN="Eric", lastN="Khafizov", age=14),
                    Friends(firstN="Jane", lastN="Volkova", age=17),
                ]
                for p in demo_friends:
                    db.session.add(p)
                db.session.commit()
        _initialized = True


@app.route('/')
def index():
    friends = Friends.query.all()
    return render_template('index.html', friends=friends)

@app.route('/add_to_cart/<int:friend_id>')
def add_to_cart(friend_id):
    friend = Friends.query.get_or_404(friend_id)
    cart = session['cart']
    cart.append(friend_id)
    session['cart'] = cart
    flash(f'"{friend.firstN}" добавлен(а) в список!', 'success')
    return redirect(url_for('index'))


@app.route('/cart')
def cart():
    cart_ids = session.get('cart', [])
    if cart_ids:
        friends = Friends.query.filter(Friends.id.in_(cart_ids)).all()
    else:
        friends = []
    return render_template('cart.html', friends=friends)

if __name__ == '__main__':
    app.run(debug=True)