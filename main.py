
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
import sqlite3
from pydantic import BaseModel
from fastapi.responses import RedirectResponse

class students(BaseModel):
    name : str
    age : int
    gender: str
    marks : int
    course : str
    image : str
    status : int

# 1. Database connection
def get_connection():
    connection = sqlite3.connect("students.db")
    return connection

    # calling fun
# 2. Create students table
def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    q = """
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        marks INTEGER,
        course TEXT,
        image TEXT,
        status INTEGER
    )
    """

    cursor.execute(q)   #	Execute SQL commands
    connection.commit()     #	Save database changes
    connection.close()      #Close connection


# 3. Create table when application starts
create_table()


# 4. Configure templates
templates = Jinja2Templates(
    directory="templates"
)



# 6. Home page

app=FastAPI()
@app.get("/")
def home(req:Request):
    # connecting db to home page/home.html
    connection=get_connection()
    cursor = connection.cursor()    
    q= "select *  from students"
    cursor.execute(q)
    students=cursor.fetchall()
    print(students)
    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={"stds" : students}
    )
#adding students details
@app.get("/students/add")
def send_std_form(req:Request):
    return templates.TemplateResponse(
        request=req,
        name="add_std.html",
        context={}

    )
#   single student details
@app.get("/students/{std_id}")
def single_std(req:Request, std_id:int):
    connection = get_connection()
    cursor = connection.cursor()
    q = "select * from students where id = ?"
    cursor.execute(q, (std_id,))
    student = cursor.fetchone()
    print(student)
    connection.close()
    return templates.TemplateResponse(
        request=req,
        name="single_std.html",
        context={
            "std": student
            }
    )
# deleting students from db
@app.post("/students/{student_id}/delete")
def delete_student(student_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    q = "DELETE FROM students WHERE id = ?"
       
    cursor.execute(q,(student_id,))
    connection.commit()
    connection.close()

    return RedirectResponse(
        url="/",
        status_code=303
    )
# sends user data to fastapi in the forms
@app.post("/students/add")

def create_std(
    name = Form(),
    age = Form(),
    gender = Form(),
    marks = Form(),
    course=Form(),
    image=Form(),
    status=Form()
):
    # creating object to class of students , adding schema data and forms(html data)
    student=students(
        name=name,
        age=age,
        gender=gender,      # left side is html , right side from base model
        marks=marks,
        course=course,
        image=image,
        status=status

    )
    # sending data into db from fastapi and adding validation into db
    values = (student.name, student.age, student.gender, student.marks, student.course, student.image, student.status)
    connection = get_connection()
    cursor = connection.cursor()
    q = """
    INSERT INTO 
    students (name,age,gender,marks,course,image,status)    
    values
    (?,?,?,?,?,?,?)
    """
    cursor.execute(q,values)
    connection.commit()
    connection.close()
    return RedirectResponse(url="/" , status_code=303)

# update students
@app.get("/students/{std_id}/edit")
def edit_std(req: Request, std_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    q = "SELECT * FROM students WHERE id=?"
    cursor.execute(q, (std_id,))

    student = cursor.fetchone()
    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="edit_std.html",
        context={"std": student}
    )


@app.post("/students/{std_id}/edit")
def update_std(
    std_id: int,
    name: str = Form(),
    age: int = Form(),
    gender: str = Form(),
    marks: int = Form(),
    course: str = Form(),
    image: str = Form(),
    status: int = Form()
):

    std_obj = students(
        name=name,
        age=age,
        gender=gender,
        marks=marks,
        course=course,
        image=image,
        status=status
    )

    q = """
        UPDATE students
        SET
        name = ?,
        age = ?,
        gender = ?,
        marks = ?,
        course = ?,
        image = ?,
        status = ?
        WHERE id = ?
    """

    values = (
        std_obj.name,
        std_obj.age,
        std_obj.gender,
        std_obj.marks,
        std_obj.course,
        std_obj.image,
        std_obj.status,
        std_id
    )

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(q, values)

    connection.commit()
    connection.close()

    return RedirectResponse(url="/", status_code=303)