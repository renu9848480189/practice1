from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Function to render the main HtMl page
@app.route('/')
def home():
    return render_template('main.html')

# Function for random number generation
@app.route('/random')
def generate_random():
    random_number = random.randint(10000, 99999)
    return f"Random Number: {random_number} </h1><a href='/'>Go to Main Page</a>"

# Function to show some content without a separate HTML page
@app.route('/content')
def content():
    return "<h1>Content Page</h1><p>Thanks Team.</p><a href='/'>Go back to Main Page</a>"

if __name__ == '__main__':
    app.run(debug=True)
