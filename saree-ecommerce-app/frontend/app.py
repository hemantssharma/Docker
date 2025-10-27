import requests
from flask import Flask, render_template_string, request

app = Flask(__name__)

API_URL = "http://backend:5000/api/sarees"

@app.route('/', methods=['GET', 'POST'])
def home():
    message = ""
    if request.method == "POST":
        name = request.form['name']
        price = request.form['price']
        resp = requests.post(API_URL, json={'name': name, 'price': price})
        message = resp.json().get("message", "")
    sarees = requests.get(API_URL).json()
    saree_list_html = ''.join([f"<li>{s['name']}: ₹{s['price']}</li>" for s in sarees])
    form_html = """
        <form method="POST">
            Saree Name: <input name="name" required>
            Price: <input name="price" type="number" required>
            <input type="submit" value="Add Saree">
        </form>
    """
    return f"<h1>Saree Store</h1>{form_html}{message}<ul>{saree_list_html}</ul>"

if __name__ == '__main__':
    app.run(host='0.0.0.0')

