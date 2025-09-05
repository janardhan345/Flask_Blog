from flask import Flask, render_template

app = Flask(__name__)

posts = [
    {
        'author': 'james',
        'title': 'post 1',
        'content': 'First content',
        'date_posted':'09/11/2001'
    },
    {
        'author' : 'Jane',
        'title': 'the night',
        'content':'second content',
        'date_posted':'17/10/2004'
    }
]

@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html', posts=posts)

@app.route("/about")
def about():
    return render_template('about.html', title='About')


if __name__ == '__main__':
    app.run(debug=True)