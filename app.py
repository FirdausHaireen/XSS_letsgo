
from flask import Flask, request, render_template_string

app = Flask(__name__)

FLAG = "FLAG{xss_filter_bypass_win}"

@app.route("/")
def index():
    q = request.args.get("q", "")
    
    # Basic WAF
    blocked = ["<script", "alert", "onerror", "onload", "iframe"]
    if any(word in q.lower() for word in blocked):
        return "Potential XSS blocked by WAF 🔥"

    # Reflecting back unsafely
    html = f'''
    <h1>Search Results for:</h1>
    <p>{q}</p>
    '''
    return render_template_string(html)

@app.route("/flag")
def flag():
    return FLAG
