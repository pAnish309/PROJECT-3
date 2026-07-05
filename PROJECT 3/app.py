from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "your_secret_key"


# ------------------------------
# DATABASE INITIALIZATION
# ------------------------------
def init_db():
    with sqlite3.connect("users.db") as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        conn.commit()

init_db()


# ------------------------------
# LOGIN REQUIRED
# ------------------------------
def login_required(page_name):
    if "username" not in session:
        session["next_page"] = page_name
        return False
    return True


# ------------------------------
# HOME
# ------------------------------
@app.route('/')
def home():
    return render_template('home.html')


# ------------------------------
# SIGNUP
# ------------------------------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        hashed_pass = generate_password_hash(password)

        try:
            with sqlite3.connect("users.db", timeout=10) as conn:
                cur = conn.cursor()
                cur.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                            (username, hashed_pass))
                conn.commit()
        except sqlite3.IntegrityError:
            return "Username already exists!"

        return redirect(url_for('login'))

    return render_template('signup.html')


# ------------------------------
# LOGIN
# ------------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    # already logged in
    if "username" in session:
        return redirect(url_for(session.get("next_page", "afterlogin")))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        with sqlite3.connect("users.db", timeout=10) as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE username=?", (username,))
            user = cur.fetchone()

        # SAFE CHECK → prevents None password crash
        if user and user[2] and check_password_hash(user[2], password):
            session["username"] = username
            return redirect(url_for(session.get("next_page", "afterlogin")))

        return "Invalid username or password. <a href='/login'>Try Again</a>"

    return render_template('login.html')


# ------------------------------
# LOGOUT
# ------------------------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


# ------------------------------
# AFTER LOGIN PAGE
# ------------------------------
@app.route('/afterlogin')
def afterlogin():
    if not login_required("afterlogin"):
        return redirect(url_for("login"))
    return render_template("Afterlogin.html")


# ------------------------------
# PROTECTED PAGES
# ------------------------------
@app.route('/about')
def about():
    if not login_required("about"):
        return redirect(url_for("login"))
    return render_template("About.html")


@app.route('/calories-calculator')
def calories_calculator():
    if not login_required("calories_calculator"):
        return redirect(url_for("login"))
    return render_template("calories calculator.html")


@app.route('/easy-to-use')
def easy_to_use():
    if not login_required("easy_to_use"):
        return redirect(url_for("login"))
    return render_template("Easy to use.html")


@app.route('/ed')
def ed():
    if not login_required("ed"):
        return redirect(url_for("login"))
    return render_template("ed.html")


@app.route('/features')
def features():
    if not login_required("features"):
        return redirect(url_for("login"))
    return render_template("FEATURES.html")


@app.route('/food-tracker')
def food_tracker():
    if not login_required("food_tracker"):
        return redirect(url_for("login"))
    return render_template("food tracker.html")


@app.route('/meal-planning')
def meal_planning():
    if not login_required("meal_planning"):
        return redirect(url_for("login"))
    return render_template("Meal planning.html")


@app.route('/nutrition-analysis')
def nutrition_analysis():
    if not login_required("nutrition_analysis"):
        return redirect(url_for("login"))
    return render_template("nutrition analysis.html")


@app.route('/nutrition-chart')
def nutrition_chart():
    if not login_required("nutrition_chart"):
        return redirect(url_for("login"))
    return render_template("nutrition chart.html")


@app.route('/personalized-goals')
def personalized_goals():
    if not login_required("personalized_goals"):
        return redirect(url_for("login"))
    return render_template("Personalized Goals.html")


@app.route('/recipe-explorer')
def recipe_explorer():
    if not login_required("recipe_explorer"):
        return redirect(url_for("login"))
    return render_template("recipe explorer.html")


@app.route('/search')
def search():
    if not login_required("search"):
        return redirect(url_for("login"))
    return render_template("search.html")


@app.route('/smart-recommendations')
def smart_recommendations():
    if not login_required("smart_recommendations"):
        return redirect(url_for("login"))
    return render_template("Smart Recommendations.html")


@app.route('/smart-suggestions')
def smart_suggestions():
    if not login_required("smart_suggestions"):
        return redirect(url_for("login"))
    return render_template("smart suggestions.html")


# ------------------------------
# RUN APP
# ------------------------------
if __name__ == "__main__":
    app.run(debug=True)
