CodeCraftHub - A beginner-friendly Flask REST API project
CodeCraftHub is a tiny, learning-focused REST API built with Python and Flask. It helps developers track courses they want to learn. All data is stored in a simple JSON file (no database). This README walks a beginner through what CodeCraftHub does, how to set it up, how to use the API, and how to test it.

</br>
1) Project overview and description
Purpose: A lightweight API to manage courses you want to learn.
Tech stack: Python, Flask (no database required).
Data storage: A plain JSON file named
courses.json
stored locally.
Endpoints focus: Create, Read, Update, and Delete (CRUD) operations for courses.
Course fields:
id: auto-generated integer starting from 1
name: string (required)
description: string (required)
target_date: string in format YYYY-MM-DD (required)
status: one of "Not Started", "In Progress", "Completed" (required)
created_at: timestamp added automatically when the course is created
This project is ideal for someone learning REST APIs, HTTP methods, and basic data persistence without a real database.

</br>
2) Features
Create a new course (POST /api/courses)
Retrieve all courses (GET /api/courses)
Retrieve a single course by ID (GET /api/courses/{id})
Update a course completely (PUT /api/courses/{id})
Partially update a course (PATCH /api/courses/{id})
Delete a course (DELETE /api/courses/{id})
Automatic JSON file creation if missing (courses.json)
Basic validation:
name, description, target_date, and status are required
target_date must be in YYYY-MM-DD format
status must be one of Not Started, In Progress, Completed
Helpful error messages for beginners
</br>
3) Installation instructions (step-by-step)
Prerequisites:

Python 3.8+ installed
Basic terminal knowledge (bash, zsh, or PowerShell)
Steps:

Clone or download the project to your computer.

Create and activate a virtual environment (optional but recommended):

macOS/Linux:
python3 -m venv venv
source venv/bin/activate
Windows (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1
Install Flask (and any required dependencies):
pip install flask
Verify you have the API code (app.py) in the project root. The code should implement the endpoints described earlier.
Notes:

The app will automatically create courses.json if it doesn’t exist when you run it.
</br>
4) How to run the application
In your terminal, navigate to the project directory.

Start the Flask app:

python app.py
By default, the app runs on http://127.0.0.1:5000
You can change host/port in the code if needed.
Optional: run in a background-friendly way or with a WSGI server (for production).
For learning, the built-in Flask server is fine.
</br>
5) API endpoints documentation (with examples)
Base path: http://127.0.0.1:5000 All endpoints under /api/courses

POST /api/courses
Purpose: Add a new course
Required fields in JSON body: name, description, target_date (YYYY-MM-DD), status
Validation: status must be one of Not Started, In Progress, Completed
Example request:
POST /api/courses
Content-Type: application/json

{
  "name": "Intro to Flask",
  "description": "Learn the basics of Flask and REST APIs",
  "target_date": "2026-05-31",
  "status": "Not Started"
}
Successful response:
Status: 201 Created
Body: the created course object (id, created_at, etc.)
Example (expected shape):

{
  "id": 1,
  "name": "Intro to Flask",
  "description": "Learn the basics of Flask and REST APIs",
  "target_date": "2026-05-31",
  "status": "Not Started",
  "created_at": "2026-04-19T12:34:56.789Z"
}
GET /api/courses
Purpose: Get all courses
Example request:
curl -X GET http://127.0.0.1:5000/api/courses
Successful response:
[
  {
    "id": 1,
    "name": "Intro to Flask",
    "description": "Learn the basics of Flask and REST APIs",
    "target_date": "2026-05-31",
    "status": "Not Started",
    "created_at": "2026-04-19T12:34:56.789Z"
  }
]
GET /api/courses/{id}
Purpose: Get a single course by ID
Example request (assuming id = 1):
curl -X GET http://127.0.0.1:5000/api/courses/1
Successful response:
{
  "id": 1,
  "name": "Intro to Flask",
  "description": "Learn the basics of Flask and REST APIs",
  "target_date": "2026-05-31",
  "status": "Not Started",
  "created_at": "2026-04-19T12:34:56.789Z"
}
PUT /api/courses/{id}
Purpose: Update a course (full replacement)
Required fields in JSON body: name, description, target_date, status
Example request:
PUT /api/courses/1
Content-Type: application/json

{
  "name": "Intro to Flask",
  "description": "Deep dive into Flask, blueprints, and REST",
  "target_date": "2026-06-15",
  "status": "In Progress"
}
Successful response:
{
  "id": 1,
  "name": "Intro to Flask",
  "description": "Deep dive into Flask, blueprints, and REST",
  "target_date": "2026-06-15",
  "status": "In Progress",
  "created_at": "2026-04-19T12:34:56.789Z"
}
PATCH /api/courses/{id}
Purpose: Partially update a course
Accepts any subset of fields: name, description, target_date, status
Example request:
PATCH /api/courses/1
Content-Type: application/json

{
  "status": "Completed"
}
Successful response:
{
  "id": 1,
  "name": "Intro to Flask",
  "description": "Deep dive into Flask, blueprints, and REST",
  "target_date": "2026-06-15",
  "status": "Completed",
  "created_at": "2026-04-19T12:34:56.789Z"
}
DELETE /api/courses/{id}
Purpose: Delete a course
Example request:
curl -X DELETE http://127.0.0.1:5000/api/courses/1
Successful response:
{
  "message": "Course 1 deleted"
}
Error responses you may see
Missing required fields on POST/PUT:
Status: 400 Bad Request
Example: {"error": "Missing required field(s): description, target_date"}
Invalid date format on target_date:
Status: 400 Bad Request
Example: {"error": "Invalid target_date. Use format YYYY-MM-DD."}
Invalid status value:
Status: 400 Bad Request
Example: {"error": "Invalid status. Allowed: Not Started, In Progress, Completed"}
Course not found (GET/PUT/PATCH/DELETE with non-existent id):
Status: 404 Not Found
Example: {"error": "Course not found"}
</br>
6) Testing instructions
Quick-start tips:

Start the server: python app.py
Use the curl commands shown in the API documentation to test each endpoint.
You can reset data by deleting the courses.json file and re-running the server (it will recreate the file).
Sample test snippets (copy-paste):

Create a course:
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"name":"Intro to Flask","description":"Learn the basics of Flask and REST APIs","target_date":"2026-05-31","status":"Not Started"}' \
  http://127.0.0.1:5000/api/courses
Get all courses:
curl -X GET -H "Accept: application/json" http://127.0.0.1:5000/api/courses
Get a course by ID (example id=1):
curl -X GET -H "Accept: application/json" http://127.0.0.1:5000/api/courses/1
Update a course (full update):
curl -X PUT \
  -H "Content-Type: application/json" \
  -d '{"name":"Intro to Flask","description":"Deep dive into Flask, blueprints, and REST","target_date":"2026-06-15","status":"In Progress"}' \
  http://127.0.0.1:5000/api/courses/1
Patch a course (partial update):
curl -X PATCH \
  -H "Content-Type: application/json" \
  -d '{"status":"Completed"}' \
  http://127.0.0.1:5000/api/courses/1
Delete a course:
curl -X DELETE -H "Accept: application/json" http://127.0.0.1:5000/api/courses/1
If you want, you can wrap these into a small script (bash or PowerShell) to automate a basic test sequence.

</br>
7) Troubleshooting common issues
Server won’t start or port is in use
Check you don’t have another process using port 5000
Run with a different port (modify app.py or set environment variable)
Missing courses.json on first run
The app should create it automatically. If not, make sure the project has write permissions in the directory.
JSON parse errors on the data file
If courses.json is corrupted, delete the file or rename it. Restart the server to recreate a clean [].
Invalid date format
Ensure target_date is exactly YYYY-MM-DD (e.g., "2026-05-31")
Invalid status value
Use one of: Not Started, In Progress, Completed
Missing required fields
Ensure you send all required fields in POST/PUT bodies
</br>
8) Project structure explanation
app.py
The main Flask application that defines all routes under /api/courses
Handles validation, CRUD operations, and JSON file persistence
courses.json
The JSON file used to store the list of courses
Created automatically if missing
Each course is a JSON object with fields: id, name, description, target_date, status, created_at
requirements.txt (optional)
If you create a virtual environment, you can put required packages here (e.g., Flask)
README.md
This file, containing instructions and API usage notes
Project tree (example):

CodeCraftHub/
    app.py
    courses.json
    requirements.txt
    README.md
</br>