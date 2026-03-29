import mysql.connector

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="Mydb@123",
    database="RentWheels"
)

cursor = conn.cursor()

# Trigger 1: Update booking status when payment is completed
trigger1 = """
CREATE TRIGGER IF NOT EXISTS update_booking_status_on_payment
AFTER UPDATE ON Payments
FOR EACH ROW
BEGIN
    IF NEW.payment_status = 'Completed' THEN
        UPDATE Bookings 
        SET status = 'Confirmed' 
        WHERE booking_id = NEW.booking_id;
    END IF;
END
"""

# Trigger 2: Update car availability when booking is confirmed
trigger2 = """
CREATE TRIGGER IF NOT EXISTS update_car_availability_on_booking
AFTER UPDATE ON Bookings
FOR EACH ROW
BEGIN
    IF NEW.status = 'Confirmed' THEN
        UPDATE Cars 
        SET is_available = 0 
        WHERE car_id = NEW.car_id;
    END IF;
END
"""

# Trigger 3: Restore car availability when booking is cancelled
trigger3 = """
CREATE TRIGGER IF NOT EXISTS restore_car_availability_on_cancellation
AFTER UPDATE ON Bookings
FOR EACH ROW
BEGIN
    IF NEW.status = 'Cancelled' THEN
        UPDATE Cars 
        SET is_available = 1 
        WHERE car_id = NEW.car_id;
    END IF;
END
"""

try:
    print("Creating Trigger 1: update_booking_status_on_payment...")
    cursor.execute(trigger1)
    print("✓ Trigger 1 created successfully!")
    
    print("\nCreating Trigger 2: update_car_availability_on_booking...")
    cursor.execute(trigger2)
    print("✓ Trigger 2 created successfully!")
    
    print("\nCreating Trigger 3: restore_car_availability_on_cancellation...")
    cursor.execute(trigger3)
    print("✓ Trigger 3 created successfully!")
    
    # Show all triggers
    print("\n" + "="*60)
    print("VERIFYING TRIGGERS:")
    print("="*60)
    cursor.execute("SHOW TRIGGERS")
    triggers = cursor.fetchall()
    
    if triggers:
        for trigger in triggers:
            print(f"\n✓ Trigger: {trigger[0]}")
            print(f"  Event: {trigger[1]} {trigger[2]}")
            print(f"  Table: {trigger[3]}")
    else:
        print("No triggers found!")
    
    conn.commit()
    print("\n" + "="*60)
    print("✅ All triggers created successfully!")
    print("="*60)
    
except Exception as e:
    print(f"❌ Error creating triggers: {e}")
    import traceback
    traceback.print_exc()

finally:
    cursor.close()
    conn.close()
