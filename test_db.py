from db_functions import connect_to_db

db = connect_to_db()

if db.is_connected():
    print("✅ Database Connected Successfully")
else:
    print("❌ Connection Failed")
