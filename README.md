
## create virtual environment I used name 'venv'

python3 -m venv venv



## Install requirement

```

pip install -r req.txt

```

## run application command
```
cd App
python attendance_management_system.py

```

## Admin User Auto-Created

```
username: admin
email: admin@gmail.com
password: Admin@1234
```

### 1. Create Department

```bash

curl -X POST http://localhost:8000/create_Department \
-H "Content-Type: application/json" \
-d '{
  "department_name": "Computer Science",
  "submitted_by": 1
}'
```

### 2. Create Student

```bash

curl -X POST http://localhost:8000/create_student \
-H "Content-Type: application/json" \
-d '{
  "full_name": "Ajay",
  "department_id": 1,
  "class_name": "B.Tech CS",
  "submitted_by": 1
}'
```

### 3. Create Course

```bash

curl -X POST http://localhost:8000/create_Course \
-H "Content-Type: application/json" \
-d '{
  "course_name": "Data Structures",
  "department_id": 1,
  "semester": "5th",
  "class_name": "B.Tech CS",
  "lecture_hours": 40,
  "submitted_by": 1
}'
```

### 4. Mark Attendance

```bash

curl -X POST http://localhost:8000/AttendanceLog/mark \
-H "Content-Type: application/json" \
-d '{
  "student_id": 1,
  "course_id": 1,
  "present": true,
  "submitted_by": 1
}'
```

### 5. Create User

```bash

curl -X POST http://localhost:8000/create_User \
-H "Content-Type: application/json" \
-d '{
  "type": "sumit",
  "full_name": "sumit kumar",
  "username": "sumit001",
  "email": "sumit@gmail.com",
  "password": "Sumit@1234",
  "submitted_by": 1
}'

```

### get data
```bash
curl --location 'http://localhost:8000/get_students' \
--header 'Authorization: bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJ1c2VybmFtZSI6ImFkbWluIiwidHlwZSI6ImFkbWluIiwiZXhwIjoxNzU0NDY4NTQ3fQ.NgrYV0sjTwIgOfA4U-3nC1pawyDcPd9ipZSAIm0pesM'

curl http://localhost:8000/get_students
curl http://localhost:8000/student/1
curl http://localhost:8000/get_course
curl http://localhost:8000/get_attendance/
curl http://localhost:8000/get_attendance/1
```



### Update Student

```bash

curl --location --request PUT 'http://localhost:8000/update_student/1' \
--header 'Content-Type: application/json' \
--data '{
  "full_name": "Arun",
  "department_id": 2,
  "class_name": "B.Tech"
}'
```

### Update Course

```bash

curl --location --request PUT 'http://localhost:8000/update_department/1' \
--header 'Content-Type: application/json' \
--data '{
  "department_name": "Computer Science",
  "submitted_by": 1
}'
```

### Update Attendance

```bash
curl --location --request PUT 'http://localhost:8000/update_attendance_log/1' \
--header 'Content-Type: application/json' \
--data '{
  "present": true,
  "student_id": 2,
  "course_id": 3
}'
```

### update course

```bash

curl --location --request PUT 'http://localhost:8000/update_course/1' \
--header 'Content-Type: application/json' \
--data '{
  "course_name": "Data Structures",
  "semester": "5th",
  "class_name": "B.Tech",
  "lecture_hours": 40,
  "department_id": 1
}
```


## Notes

- don't update data without id otherwise it give us missing error
- please add header Authorization with bearer <token>