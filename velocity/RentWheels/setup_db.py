#!/usr/bin/env python3
"""
Setup script to create RentWheels database and tables from rentwheels_db_mysql.sql
"""

import mysql.connector
import os

def setup_database():
    try:
        # Step 1: Connect to MySQL without a database (to create the DB)
        print("📌 Connecting to MySQL server on port 3307...")
        conn = mysql.connector.connect(
            host="localhost",
            port=3307,
            user="root",
            password="Mydb@123"
        )
        cursor = conn.cursor()
        print("✅ Connected to MySQL server!")

        # Step 2: Read SQL file
        sql_file_path = os.path.join(os.path.dirname(__file__), 'rentwheels_db_mysql.sql')
        if not os.path.exists(sql_file_path):
            print(f"❌ Error: {sql_file_path} not found!")
            return False

        with open(sql_file_path, 'r', encoding='utf-8') as f:
            sql_content = f.read()

        print("📌 Executing SQL schema...")
        
        # Step 3: Split by semicolon and execute each statement
        statements = sql_content.split(';')
        for statement in statements:
            statement = statement.strip()
            if statement:  # Skip empty statements
                try:
                    cursor.execute(statement)
                    print(f"✅ Executed: {statement[:50]}...")
                except Exception as e:
                    print(f"⚠️ Warning: {e}")

        # Commit all changes
        conn.commit()
        print("\n✅ Database setup completed successfully!")
        
        # Step 4: Verify tables
        cursor.execute("USE RentWheels")
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print("\n📌 Tables created:")
        for table in tables:
            print(f"  - {table[0]}")

        cursor.close()
        conn.close()
        return True

    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        return False

if __name__ == '__main__':
    success = setup_database()
    exit(0 if success else 1)
