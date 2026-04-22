from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="shahza123",
    database="hotel_db"
)
cursor = conn.cursor()

# HOME PAGE - SHOW AVAILABLE ROOMS BASED ON DATE
@app.route('/', methods=['GET','POST'])
def home():
    rooms = []

    if request.method == 'POST':
        check_in = request.form['check_in']
        check_out = request.form['check_out']

        query = """
        SELECT * FROM rooms WHERE room_id NOT IN (
            SELECT room_id FROM bookings
            WHERE (%s BETWEEN check_in AND check_out)
            OR (%s BETWEEN check_in AND check_out)
        )
        """

        cursor.execute(query, (check_in, check_out))
        rooms = cursor.fetchall()

        return render_template('index.html', rooms=rooms, check_in=check_in, check_out=check_out)

    return render_template('index.html', rooms=rooms)


# BOOK ROOM
@app.route('/book', methods=['POST'])
def book():
    name = request.form['name']
    phone = request.form['phone']
    address = request.form['address']
    id_proof = request.form['id_proof']
    email = request.form['email']
    room_id = request.form['room']
    check_in = request.form['check_in']
    check_out = request.form['check_out']

    cursor.execute(
        "INSERT INTO customers (name, phone, address, id_proof, email) VALUES (%s,%s,%s,%s,%s)",
        (name, phone, address, id_proof, email)
    )
    cust_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO bookings (customer_id, room_id, check_in, check_out, payment_status) VALUES (%s,%s,%s,%s,%s)",
        (cust_id, room_id, check_in, check_out, "Not Paid")
    )

    conn.commit()

    return redirect('/')

app.run(debug=True)