from flask import Flask

# Create a Flask application instance
#use normal python to run it
app = Flask(__name__)

# Define a route for the homepage
@app.route('/')
def hello_world():
    return 'Hello, World!'

# The main entry point to run the application
if __name__ == '__main__':
    # Run the app in debug mode so it reloads automatically on changes
    app.run(debug=True)