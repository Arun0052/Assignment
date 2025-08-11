from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from DB.database_config import engine,session_local


Base = declarative_base()


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String(50), nullable=False)
    full_name = Column(String(255), nullable=False)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    submitted_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    submitted_by_user = relationship("User", remote_side=[id])
    submitted_departments = relationship("Department", back_populates="submitted_by_user")
    submitted_students = relationship("Student", back_populates="submitted_by_user")
    submitted_courses = relationship("Course", back_populates="submitted_by_user")
    submitted_attendance = relationship("AttendanceLog", back_populates="submitted_by_user")

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', type='{self.type}')>"


class Department(Base):
    __tablename__ = 'departments'

    id = Column(Integer, primary_key=True, autoincrement=True)
    department_name = Column(String(255), nullable=False)
    submitted_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    submitted_by_user = relationship("User", back_populates="submitted_departments")
    students = relationship("Student", back_populates="department")
    courses = relationship("Course", back_populates="department")

    def __repr__(self):
        return f"<Department(id={self.id}, name='{self.department_name}')>"


class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(255), nullable=False)
    department_id = Column(Integer, ForeignKey('departments.id'), nullable=False, index=True)
    class_name = Column('class', String(100), nullable=False)  # 'class' is a reserved word
    submitted_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    department = relationship("Department", back_populates="students")
    submitted_by_user = relationship("User", back_populates="submitted_students")
    attendance_records = relationship("AttendanceLog", back_populates="student")

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.full_name}', class='{self.class_name}')>"


class Course(Base):
    __tablename__ = 'courses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_name = Column(String(255), nullable=False)
    department_id = Column(Integer, ForeignKey('departments.id'), nullable=False, index=True)
    semester = Column(String(50), nullable=False)
    class_name = Column('class', String(100), nullable=False)  # 'class' is a reserved word
    lecture_hours = Column(Integer, nullable=False)
    submitted_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    department = relationship("Department", back_populates="courses")
    submitted_by_user = relationship("User", back_populates="submitted_courses")
    attendance_records = relationship("AttendanceLog", back_populates="course")

    def __repr__(self):
        return f"<Course(id={self.id}, name='{self.course_name}', semester='{self.semester}')>"


class AttendanceLog(Base):
    __tablename__ = 'attendance_log'

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False, index=True)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False, index=True)
    present = Column(Boolean, nullable=False, default=False)
    submitted_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    student = relationship("Student", back_populates="attendance_records")
    course = relationship("Course", back_populates="attendance_records")
    submitted_by_user = relationship("User", back_populates="submitted_attendance")

    def __repr__(self):
        return f"<AttendanceLog(id={self.id}, student_id={self.student_id}, course_id={self.course_id}, present={self.present})>"



def create_tables(engine):
    Base.metadata.create_all(engine)



if __name__ == "__main__":

    session=session_local()
    try:
        admin_user = User(
            type="admin",
            full_name="Admin User",
            username="admin",
            email="admin@example.com",
            password="hashed_password_here"
        )
        session.add(admin_user)
        session.commit()
        cs_dept = Department(
            department_name="Computer Science",
            submitted_by=admin_user.id
        )
        session.add(cs_dept)
        session.commit()

        student = Student(
            full_name="John Doe",
            department_id=cs_dept.id,
            class_name="CS-2024",
            submitted_by=admin_user.id
        )
        session.add(student)
        session.commit()
        course = Course(
            course_name="Database Systems",
            department_id=cs_dept.id,
            semester="Fall 2024",
            class_name="CS-2024",
            lecture_hours=3,
            submitted_by=admin_user.id
        )
        session.add(course)
        session.commit()

        attendance = AttendanceLog(
            student_id=student.id,
            course_id=course.id,
            present=True,
            submitted_by=admin_user.id
        )
        session.add(attendance)
        session.commit()
        print("Database setup completed successfully!")
    except Exception as e:
        session.rollback()
        print(f"Error: {e}")
    finally:
        session.close()