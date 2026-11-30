
from database import connect_database


# 1. ADD BOOK
def add_book():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n===== ADD NEW BOOK =====")

    book_name = input("Enter Book Name: ").strip()
    author = input("Enter Author Name: ").strip()

    try:
        quantity = int(input("Enter Quantity: "))

        if not book_name or not author:
            print("Book Name and Author are required!")

        elif quantity <= 0:
            print("Quantity must be greater than zero!")

        else:
            query = """
            INSERT INTO books (book_name, author, quantity)
            VALUES (%s, %s, %s)
            """

            values = (book_name, author, quantity)

            cursor.execute(query, values)
            connection.commit()

            print("Book Added Successfully!")

    except ValueError:
        print("Please Enter Valid Quantity!")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()


# 2. VIEW BOOKS
def view_books():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("VIEW BOOKS FUNCTION CALLED")
    print("\n===== ALL BOOKS =====")

    cursor.execute("SELECT * FROM books")

    records = cursor.fetchall()

    if records:

        for book in records:
            print("-------------------------")
            print("Book ID:", book[0])
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Quantity:", book[3])

    else:
        print("No Books Available!")

    cursor.close()
    connection.close()


# 3. SEARCH BOOK
def search_book():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n===== SEARCH BOOK =====")

    print("1. Search by Book ID")
    print("2. Search by Book Name")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        book_id = input("Enter Book ID: ")

        cursor.execute(
            "SELECT * FROM books WHERE book_id = %s",
            (book_id,)
        )

    elif choice == "2":

        book_name = input("Enter Book Name: ")

        cursor.execute(
            "SELECT * FROM books WHERE book_name LIKE %s",
            ("%" + book_name + "%",)
        )

    else:
        print("Invalid Choice!")
        cursor.close()
        connection.close()
        return

    records = cursor.fetchall()

    if records:

        for book in records:
            print("-------------------------")
            print("Book ID:", book[0])
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Quantity:", book[3])

    else:
        print("Book Not Found!")

    cursor.close()
    connection.close()



# 4. UPDATE BOOK
def update_book():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n===== UPDATE BOOK =====")

    try:
        book_id = int(input("Enter Book ID to Update: "))

        # Check whether book exists
        cursor.execute(
            "SELECT * FROM books WHERE book_id = %s",
            (book_id,)
        )

        book = cursor.fetchone()

        if book is None:
            print("Book Not Found!")

        else:
            print("\nCurrent Book Details:")
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Quantity:", book[3])

            print("\nEnter New Details")

            new_name = input("Enter New Book Name: ").strip()
            new_author = input("Enter New Author Name: ").strip()
            new_quantity = int(input("Enter New Quantity: "))

            if not new_name or not new_author:
                print("Book Name and Author are required!")

            elif new_quantity < 0:
                print("Quantity cannot be negative!")

            else:
                query = """
                UPDATE books
                SET book_name = %s,
                    author = %s,
                    quantity = %s
                WHERE book_id = %s
                """

                values = (
                    new_name,
                    new_author,
                    new_quantity,
                    book_id
                )

                cursor.execute(query, values)
                connection.commit()

                print("Book Updated Successfully!")

    except ValueError:
        print("Please Enter Valid Numbers!")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()


# 5. DELETE BOOK
def delete_book():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n===== DELETE BOOK =====")

    try:
        book_id = int(input("Enter Book ID to Delete: "))

        cursor.execute(
            "SELECT * FROM books WHERE book_id = %s",
            (book_id,)
        )

        book = cursor.fetchone()

        if book is None:
            print("Book Not Found!")

        else:
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Quantity:", book[3])

            confirm = input("Are you sure you want to delete? (yes/no): ")

            if confirm.lower() == "yes":

                cursor.execute(
                    "DELETE FROM books WHERE book_id = %s",
                    (book_id,)
                )

                connection.commit()

                print("Book Deleted Successfully!")

            else:
                print("Delete Cancelled!")

    except ValueError:
        print("Please Enter Valid Book ID!")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()

# 6. ISSUE BOOK

def issue_book():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n===== ISSUE BOOK =====")

    try:
        book_id = int(input("Enter Book ID: "))
        student_name = input("Enter Student Name: ").strip()

        if not student_name:
            print("Student Name is required!")

        else:
            cursor.execute(
                "SELECT quantity FROM books WHERE book_id = %s",
                (book_id,)
            )

            book = cursor.fetchone()

            if book is None:
                print("Book Not Found!")

            elif book[0] <= 0:
                print("Book is Not Available!")

            else:
                cursor.execute(
                    """INSERT INTO issued_books
                    (book_id, student_name, issue_date)
                    VALUES (%s, %s, CURDATE())""",
                    (book_id, student_name)
                )

                cursor.execute(
                    "UPDATE books SET quantity = quantity - 1 WHERE book_id = %s",
                    (book_id,)
                )

                connection.commit()

                print("Book Issued Successfully!")

    except ValueError:
        print("Please Enter Valid Book ID!")

    except Exception as e:
        connection.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()

        # 7. RETURN BOOK

def return_book():

    connection = connect_database()

    if connection is None:
        return

    cursor = connection.cursor()

    print("\n===== RETURN BOOK =====")

    try:
        issue_id = int(input("Enter Issue ID: "))

        cursor.execute(
            """SELECT book_id FROM issued_books
            WHERE issue_id = %s AND return_date IS NULL""",
            (issue_id,)
        )

        record = cursor.fetchone()

        if record is None:
            print("Active Issue Record Not Found!")

        else:
            book_id = record[0]

            cursor.execute(
                """UPDATE issued_books
                SET return_date = CURDATE()
                WHERE issue_id = %s""",
                (issue_id,)
            )

            cursor.execute(
                """UPDATE books
                SET quantity = quantity + 1
                WHERE book_id = %s""",
                (book_id,)
            )

            connection.commit()

            print("Book Returned Successfully!")

    except ValueError:
        print("Please Enter Valid Issue ID!")

    except Exception as e:
        connection.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        connection.close()