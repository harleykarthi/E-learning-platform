from flask import Flask, render_template

app = Flask(__name__)

# Home Route → Redirect LMS Page
@app.route("/")
def home():
    return render_template("courses.html")

# Run Server
if __name__ == "__main__":
    app.run(debug=True)