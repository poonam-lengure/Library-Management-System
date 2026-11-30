import mysql.connector
from mysql.connector import Error


def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="POONAM@15",
            database="library_db"
        )

        if connection.is_connected():
            print("Database Connected Successfully!")
            return connection

    except Error as e:
        print("Database Connection Failed:", e)

    return None
