
import sqlite3


# Connect to the database
def get_connection():
    return sqlite3.connect("contacts.db")


# Create the table and insert sample data
def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        with open("schema.sql", "r") as file:
            schema = file.read()

        cursor.executescript(schema)

        # Check if the contacts table is empty
        cursor.execute("SELECT COUNT(*) FROM contacts")
        count = cursor.fetchone()[0]

        if count == 0:
            with open("seed.sql", "r") as file:
                seed = file.read()

            cursor.executescript(seed)

        connection.commit()

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        connection.close()


# Add a new contact
def add_record(first_name, last_name, email, phone):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO contacts (first_name, last_name, email, phone) VALUES (?, ?, ?, ?)",
            (first_name, last_name, email, phone)
        )

        connection.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError:
        raise ValueError("Email already exists or a required value is missing.")

    except sqlite3.Error as error:
        raise error

    finally:
        connection.close()


# Get all contacts
def get_all_records():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM contacts")
        records = cursor.fetchall()

        return records

    except sqlite3.Error as error:
        raise error

    finally:
        connection.close()


# Find one contact using its ID
def get_record(contact_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT * FROM contacts WHERE id = ?",
            (contact_id,)
        )

        record = cursor.fetchone()

        return record

    except sqlite3.Error as error:
        raise error

    finally:
        connection.close()


# Update an existing contact
def update_record(contact_id, first_name, last_name, email, phone):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "UPDATE contacts SET first_name = ?, last_name = ?, email = ?, phone = ? WHERE id = ?",
            (first_name, last_name, email, phone, contact_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.IntegrityError:
        raise ValueError("Email already exists or a required value is missing.")

    except sqlite3.Error as error:
        raise error

    finally:
        connection.close()


# Delete a contact
def delete_record(contact_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM contacts WHERE id = ?",
            (contact_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error as error:
        raise error

    finally:
        connection.close()
