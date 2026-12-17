from flask import Flask, render_template



app = Flask(__name__)


@app.route('/')
def homepage():
    return render_template('homepage.html')


@app.route('/about')
def aboutpage():
    data = ['Telefon',' Laptop','Tablet','Smartwatch']
    
    return render_template('about.html' , data=data)








if __name__ == '__main__':
    app.run(debug=True)
