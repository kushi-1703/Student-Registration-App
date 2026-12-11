from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="student_db"
    )

    name = request.form['name']
    dept = request.form['department']
    year = request.form['year']

    cursor = db.cursor()

    sql = "INSERT INTO students (name, department, year) VALUES (%s, %s, %s)"

    cursor.execute(sql, (name, dept, year))
    db.commit()

    cursor.close()
    db.close()

    return "Student Registered Successfully!"

if __name__ == '__main__':
    app.run(debug=True)