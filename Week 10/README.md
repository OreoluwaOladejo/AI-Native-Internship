
# Contact Management System

## Description

A simple Contact Management System built with Python and SQLite.

The application allows users to create, view, search, update and delete contacts through a command-line menu.

## Technologies Used

- Python
- SQLite
- SQL

## Project Structure

- schema.sql: Creates the contacts table.
- seed.sql: Inserts sample contacts.
- database.py: Handles database connections and CRUD operations.
- main.py: Handles user input, menu options and displaying results.
- contacts.db: Stores the contact records.
- screenshots/: Contains screenshots of the application.

## Database Schema

The contacts table contains:

| Column | Data Type | Constraint |
|---|---|---|
| id | INTEGER | Primary Key |
| first_name | TEXT | NOT NULL |
| last_name | TEXT | NOT NULL |
| email | TEXT | NOT NULL, UNIQUE |
| phone | TEXT | NOT NULL |

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run the application:

```bash
python main.py
```

The database and table will be initialized automatically.

## Python Objects and Database Records

Each row in the contacts table represents one contact record.

Python retrieves these records as tuples using SQLite's fetchall() and fetchone() methods.

The application uses these tuples to display contact information, while INSERT, UPDATE and DELETE statements modify the stored records.


## Demo
https://drive.google.com/file/d/1urZIG6kynaLioOBk6JR6t2_8FU6m1vXx/view?usp=sharing

