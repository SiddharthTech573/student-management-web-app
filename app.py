from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="student_mgt"
)

cursor = conn.cursor()

# HOME PAGE (READ)
@app.route('/')
def index():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    return render_template('index.html', students=students)

# ADD STUDENT
@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['name']
        course = request.form['course']
        email = request.form['email']
        phone = request.form['phone']

        sql = """
        INSERT INTO students
        (name, course, email, phone)
        VALUES (%s,%s,%s,%s)
        """

        values = (name, course, email, phone)

        cursor.execute(sql, values)
        conn.commit()

        return redirect('/')

    return render_template('add_student.html')

# UPDATE STUDENT
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):

    if request.method == 'POST':

        name = request.form['name']
        course = request.form['course']
        email = request.form['email']
        phone = request.form['phone']

        sql = """
        UPDATE students
        SET name=%s,
            course=%s,
            email=%s,
            phone=%s
        WHERE id=%s
        """

        values = (name, course, email, phone, id)

        cursor.execute(sql, values)
        conn.commit()

        return redirect('/')

    cursor.execute(
        "SELECT * FROM students WHERE id=%s",
        (id,)
    )

    student = cursor.fetchone()

    return render_template(
        'edit_student.html',
        student=student
    )

# DELETE STUDENT
@app.route('/delete/<int:id>')
def delete_student(id):

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
