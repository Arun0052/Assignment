import bcrypt
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from DB.database_config import get_db,session_local,engine
from sqlalchemy.orm import Session
from DB.model import Student,User,Course,AttendanceLog,Department,create_tables
from passlib.hash import bcrypt
from Schemas import UserLogin,StudentCreate,StudentUpdate,CourseUpdate,CourseCreate,UserUpdate,UserCreate,AttendanceLogUpdate,AttendanceLogCreate,DepartmentCreate,DepartmentUpdate
from Auth import create_access_token
from Dependencies import get_current_user

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def onstart():

    create_tables(engine)

    db = session_local()
    admin = db.query(User).filter(User.username == "admin").first()
    if not admin:
        admin_user = User(
            type="admin",
            full_name="Admin",
            username="admin",
            email="admin@gmail.com",
            password=bcrypt.hash("Admin@1234")
        )
        db.add(admin_user)
        db.commit()
        print("✅ Admin user created.")
    else:
        print("ℹ️ Admin user already exists.")

    db.close()


@app.get("/")
def root( db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == "admin").first()
    if not user or not bcrypt.verify("Admin@1234", user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"user_id": user.id, "username": user.username, "type": user.type})
    return {"message":"Admin user created", "user":"admin","email":"admin@gmail.com","password":"Admin@1234","access_token": token, "token_type": "bearer"}



# create student update and get
@app.post("/create_student")
def create_student(data: StudentCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    student = Student(**data.dict())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@app.put("/update_student/{id}")
def update_student(id: int, data: StudentUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student

@app.get("/get_students")
def get_students(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return db.query(Student).all()

@app.get("/student/{id}")
def student_by_id(id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.post("/create_Department")
def create_Department(data: DepartmentCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    dept = Department(**data.dict())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept

@app.get("/departments")
def get_departments(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return db.query(Department).all()

@app.put("/update_department/{id}")
def update_department(id: int, data: DepartmentUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    department = db.query(Department).filter(Department.id == id).first()
    if not department:
        raise HTTPException(status_code=404, detail="Department not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(department, key, value)

    db.commit()
    db.refresh(department)
    return department


#user create update and get
@app.post("/create_User")
def create_User(data: UserCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    hashed_password = bcrypt.hash(data.password)
    user = User(**data.dict(exclude={"password"}), password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@app.get("/users")
def users(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return db.query(User).all()

@app.get("/users/{id}")
def get_users_id(id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/update_user/{id}")
def update_user(id: int, data: UserUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = data.dict(exclude_unset=True)
    if "password" in update_data:
        update_data["password"] = bcrypt.hash(update_data["password"])

    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user



# course create update and get
@app.post("/create_Course")
def Course_create(data: CourseCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    course = Course(**data.dict())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course

@app.put("/update_course/{id}")
def update_course(id: int, data: CourseUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    course = db.query(Course).filter(Course.id == id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)
    return course

@app.get("/get_course")
def get_course(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    course=db.query(Course).all()
    return course


@app.post("/AttendanceLog/mark")
def AttendanceLog_mark(data: AttendanceLogCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    log = AttendanceLog(**data.dict())
    db.add(log)
    db.commit()
    db.refresh(log)
    return log

@app.get("/get_attendance/")
def get_attendance(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return db.query(AttendanceLog).all()

@app.get("/get_attendance/{id}")
def get_attendance_by_id(id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    log = db.query(AttendanceLog).filter(AttendanceLog.id == id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return log

@app.put("/update_attendance_log/{id}")
def update_attendance(id: int, data: AttendanceLogUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    log = db.query(AttendanceLog).filter(AttendanceLog.id == id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Attendance record not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(log, key, value)
    db.commit()
    db.refresh(log)
    return log







if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
