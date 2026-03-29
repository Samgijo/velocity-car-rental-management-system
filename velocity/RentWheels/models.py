import mysql.connector

# Database connection function
def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="Mydb@123",
        database="RentWheels"
    )
    return conn

# ✅ Function to fetch all cars
def get_all_cars():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Cars")  # Ensure the table exists
    cars = cursor.fetchall()
    conn.close()
    return cars

# ✅ Function to add a booking
def add_booking(user_id, car_id, start_date, end_date, total_price):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Bookings (user_id, car_id, start_date, end_date, total_price) VALUES (%s, %s, %s, %s, %s)",
        (user_id, car_id, start_date, end_date, total_price),
    )
    conn.commit()
    conn.close()
    return True

# ✅ Function to fetch all bookings
def get_user_bookings(user_id):
    conn = get_db_connection()  # Establish connection
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.booking_id, c.car_name, b.start_date, b.end_date, b.total_price, b.status, b.created_at
        FROM Bookings b
        JOIN Cars c ON b.car_id = c.car_id
        WHERE b.user_id = %s
        ORDER BY b.created_at DESC
    """, (user_id,))
    bookings_tuples = cursor.fetchall()  # Fetch results
    conn.close()  # Close connection
    
    # Convert tuples to dictionaries for template access
    bookings = []
    for row in bookings_tuples:
        bookings.append({
            "booking_id": row[0],
            "car_name": row[1],
            "start_date": row[2],
            "end_date": row[3],
            "total_price": row[4],
            "status": row[5],
            "created_at": row[6]
        })
    
    return bookings  # Return list of dictionaries

# ✅ Function to update booking status
def get_booking_details(booking_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    SELECT 
        b.booking_id, 
        u.full_name AS user_name, 
        c.car_name, 
        c.model AS car_model, 
        b.start_date, 
        b.end_date, 
        b.total_price, 
        b.status 
    FROM Bookings b
    JOIN Users u ON b.user_id = u.user_id
    JOIN Cars c ON b.car_id = c.car_id
    WHERE b.booking_id = %s
    """
    cursor.execute(query, (booking_id,))
    result = cursor.fetchone()
    
    conn.close()

    if result:
        return {
            "booking_id": result[0],
            "user_name": result[1],
            "car_name": result[2],
            "car_model": result[3],
            "start_date": result[4],
            "end_date": result[5],
            "total_price": result[6],
            "status": result[7]
        }
    return None
