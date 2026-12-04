from db import check_db_connection

if check_db_connection():
    print("MySQL connection successful")
else:
    print("MySQL connection unsuccessful")