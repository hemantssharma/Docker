import os
import mysql.connector
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "mysql"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", "yourpassword"),
        database=os.getenv("MYSQL_DB", "sareedb")
    )

@app.route('/api/sarees', methods=['GET'])
def get_sarees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM sarees")
    sarees = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(sarees)

@app.route('/api/sarees', methods=['POST'])
def add_saree():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO sarees (name, price) VALUES (%s, %s)", (data['name'], data['price']))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Saree added!"}, 201

if __name__ == '__main__':
    app.run(host='0.0.0.0')

