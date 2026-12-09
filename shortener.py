from flask import Flask, request, redirect, jsonify, render_template_string
import random
import string

app = Flask(__name__)


urls = {}

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>CodeAlpha URL Shortener</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 100px; background: #f4f4f4; }
        input { padding: 10px; width: 400px; border-radius: 5px; border: 1px solid #ccc; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
        .box { background: white; padding: 30px; width: 550px; margin: auto; border-radius: 10px; box-shadow: 0 0 10px #ccc; }
    </style>
</head>
<body>
    <div class="box">
        <h1>🔗 CodeAlpha URL Shortener</h1>
        <form method="POST" action="/shorten">
            <input type="url" name="long_url" placeholder="Enter long URL here..." required>
            <br><br>
            <button type="submit">Shorten</button>
        </form>
        {% if short_url %}
        <p>Short URL: <a href="{{ short_url }}" target="_blank">{{ short_url }}</a></p>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.form.get('long_url')
    if not long_url.startswith(('http://', 'https://')):
        long_url = 'https://' + long_url
    
    code = generate_code()
    urls[code] = long_url
    short_url = request.host_url + code
    return render_template_string(HTML, short_url=short_url)

@app.route('/<code>')
def redirect_url(code):
    long_url = urls.get(code)
    if long_url:
        return redirect(long_url)
    return "URL not found!", 404

if __name__ == '__main__':
    app.run(debug=True)
