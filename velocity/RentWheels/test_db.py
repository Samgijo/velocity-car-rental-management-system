from db_connection import get_db_connection

def main():
    conn = get_db_connection()
    if not conn:
        print("⚠️ Connection failed. See previous error message.")
        return

    try:
        cursor = conn.cursor()
        # Use a MySQL-compatible query to list tables for the current database
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        print("📌 Tables in the database:")
        if not tables:
            print("- No tables found in the connected database.")
        for table in tables:
            print(f"- {table[0]}")

    except Exception as e:
        print(f"Error while querying database: {e}")
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()

if __name__ == '__main__':
    main()
