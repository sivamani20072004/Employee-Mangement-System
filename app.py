from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('employee.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table automatically
conn = get_db_connection()

conn.execute('''
CREATE TABLE IF NOT EXISTS employees(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    department TEXT NOT NULL,
    salary INTEGER NOT NULL
)
''')

conn.commit()
conn.close()

@app.route('/')
def index():
    conn = get_db_connection()
    employees = conn.execute(
        "SELECT * FROM employees ORDER BY id"
    ).fetchall()
    conn.close()

    return render_template(
        "index.html",
        employees=employees
    )

@app.route('/add', methods=['POST'])
def add_employee():

    name = request.form['name']
    email = request.form['email']
    department = request.form['department']
    salary = request.form['salary']

    conn = get_db_connection()

    conn.execute(
        "INSERT INTO employees(name,email,department,salary) VALUES(?,?,?,?)",
        (name,email,department,salary)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/edit/<int:id>')
def edit(id):

    conn = get_db_connection()

    employee = conn.execute(
        "SELECT * FROM employees WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit.html",
        employee=employee
    )

@app.route('/update/<int:id>', methods=['POST'])
def update(id):

    name = request.form['name']
    email = request.form['email']
    department = request.form['department']
    salary = request.form['salary']

    conn = get_db_connection()

    conn.execute(
        """
        UPDATE employees
        SET name=?,email=?,department=?,salary=?
        WHERE id=?
        """,
        (name,email,department,salary,id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM employees WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)