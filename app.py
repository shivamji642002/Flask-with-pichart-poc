from collections import Counter
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app = Flask(__name__)

# MySQL Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ji642002@localhost/studentdb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Home (List Students + Pie Chart Data)
@app.route('/')
def Index():
    query = text("SELECT * FROM students")
    students = db.session.execute(query).fetchall()

    # Count students per course
    courses = [s[3] for s in students if s[3]]   # s[3] is "course"
    course_data = dict(Counter(courses))

    return render_template('index.html', students=students, course_data=course_data)

# Add Student Page
@app.route('/add')
def add():
    return render_template('add.html')

# Insert Student
@app.route('/insert', methods=['POST'])
def insert():
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']

    query = text("INSERT INTO students (name, email, course) VALUES (:name, :email, :course)")
    db.session.execute(query, {"name": name, "email": email, "course": course})
    db.session.commit()

    return redirect(url_for('Index'))

# Edit Student Page
@app.route('/edit/<int:id>')
def edit(id):
    query = text("SELECT * FROM students WHERE id=:id")
    student = db.session.execute(query, {"id": id}).fetchone()
    return render_template('edit.html', student=student)

# Update Student
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']

    query = text("UPDATE students SET name=:name, email=:email, course=:course WHERE id=:id")
    db.session.execute(query, {"name": name, "email": email, "course": course, "id": id})
    db.session.commit()

    return redirect(url_for('Index'))

# Delete Student
@app.route('/delete/<int:id>')
def delete(id):
    query = text("DELETE FROM students WHERE id=:id")
    db.session.execute(query, {"id": id})
    db.session.commit()

    return redirect(url_for('Index'))

if __name__ == "__main__":
    app.run(debug=True)
