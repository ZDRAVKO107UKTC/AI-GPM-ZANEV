from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# MySQL connection configuration
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'kindergarden_website'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM kindergarten")
    kindergarten_info = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('index.html', kindergarten=kindergarten_info)

@app.route('/activities')
def activities():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM activities ORDER BY date, time")
    activities_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('activities.html', activities=activities_list)

@app.route('/rules')
def rules():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM rules ORDER BY id")
    rules_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('rules.html', rules=rules_list)

@app.route('/contact')
def contact():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contact_info")
    contact_info = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('contact.html', contact=contact_info)

@app.route('/request_visit', methods=['GET', 'POST'])
def request_visit():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        message = request.form['message']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = "INSERT INTO visit_requests (name, email, phone, message) VALUES (%s, %s, %s, %s)"
        values = (name, email, phone, message)
        cursor.execute(query, values)
        conn.commit()
        cursor.close()
        conn.close()

        flash('Заявката ви е изпратена успешно!', 'success')
        return redirect(url_for('index'))

    return render_template('request_visit.html')

@app.route('/calendar')
def calendar():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM event_calendar ORDER BY date, time")
    events_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('event_calendar.html', events=events_list)

@app.route('/gallery')
def gallery():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM gallery ORDER BY uploaded_at DESC")
    images_list = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('gallery.html', images=images_list)

if __name__ == '__main__':
    app.run(debug=True)
