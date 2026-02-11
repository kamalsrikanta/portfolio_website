from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('home.html')

# About Page
@app.route('/about')
def about():
    return render_template('about.html')

# Skills Page
@app.route('/skills')
def skills():
    return render_template('skills.html')

# Projects Page
@app.route('/projects')
def projects():
    return render_template('projects.html')

# Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        print("New Contact Message")
        print("Name:", name)
        print("Email:", email)
        print("Message:", message)

    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
