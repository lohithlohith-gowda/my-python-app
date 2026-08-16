import os
import time
from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

def check_db_connection():
    for i in range(3):
        try:
            conn = psycopg2.connect(
                host=os.environ.get('DB_HOST', 'db'),
                database=os.environ.get('DB_NAME', 'mydb'),
                user=os.environ.get('DB_USER', 'myuser'),
                password=os.environ.get('DB_PASSWORD', 'mypassword')
            )
            conn.close()
            return "Connected"
        except Exception:
            time.sleep(2)
    return "Disconnected"

@app.route('/', methods=['GET', 'POST'])
def home():
    db_status = check_db_connection()
    login_message = None
    
    # Check if a user submitted the form
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple mockup check (You can extend this to database checks later)
        if username == "admin" and password == "password123":
            login_message = "✅ Login Successful! Welcome back, admin."
        else:
            login_message = "❌ Invalid credentials. Try username: admin / password: password123"

    return render_template('index.html', db_status=db_status, login_message=login_message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)