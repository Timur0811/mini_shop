from flask import Flask, render_template, request , redirect
import sqlite3
def connect_db():
    db = sqlite3.connect('my_db.db')
    return db
db = connect_db()
# db.execute('''
# CREATE TABLE IF NOT EXISTS product(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# name TEXT NOT NULL,
# price INTEGER NOT NULL,
# desc TEXT NOT NULL,
# image TEXT NOT NULL)
# ''')

def add_to_db(name, price, desc, image):
    cursor = db.cursor()
    cursor.execute('''INSERT INTO product(name, price, desc, image) VALUES(?, ?, ?, ?)''', (name, price, desc, image))
    db.commit()






app = Flask(__name__)


@app.route('/')
def homepage():
    return render_template('homepage.html')


@app.route('/about')
def aboutpage():
    return render_template('about.html' ,)

@app.route('/add_product', methods=['GET', 'POST'])
def add_pr():
    if request.method == 'POST':
        name = request.form.get('name')
        price = request.form.get('price')
        desc = request.form.get('description')
        image = request.files.get('image')
        add_to_db(name=name, price=price, desc=desc, image=image)
        return redirect('/')
    return render_template('add.html')











if __name__ == '__main__':
    app.run(debug=True)
