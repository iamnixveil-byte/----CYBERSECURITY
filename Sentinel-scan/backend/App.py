from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")

def home():
     return render_template('index.html')

@app.route("/user/<username>")
def user_info(username):
    return f"User info for {username}"

if __name__ == "__main__":
    app.run(debug = True)