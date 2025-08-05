from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

FLAG = "pkb{xss_filter_bypass}"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        query = request.form.get("q", "")
        return redirect(url_for("search", q=query))
    
    return '''
        <h2>Search Something</h2>
        <form method="POST">
            <input name="q" placeholder="Search here">
            <button type="submit">Search</button>
        </form>
    '''

@app.route("/search")
def search():
    q = request.args.get("q", "")

    # Basic WAF
    blocked = ["<script", "alert", "onerror", "onload", "iframe"]
    if any(word in q.lower() for word in blocked):
        return "Potential XSS blocked by WAF 🔥"

    # Reflect input unsafely
    html = f'''
    <h1>Search Results for:</h1>
    <p>{q}</p>
    <br><a href="/">Back</a>
    '''
    return render_template_string(html)

@app.route("/flag")
def flag():
    return FLAG
