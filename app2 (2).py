from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__, template_folder='my_templates', static_folder='my_static', static_url_path='/static')


# Step 1: Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",      
    password="Akshaya@2005#", 
    database="akshdb1"   
)

@app.route('/')
def home():
    return "Flask is connected to MySQL! "

# Example API: fetch first 10 rows from employee_attrition
@app.route('/employees')
def get_employees():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employee LIMIT 10")
    result = cursor.fetchall()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=8080)