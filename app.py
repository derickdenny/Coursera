# app.py
# A beginner-friendly Flask REST API for CodeCraftHub
# - All CRUD operations for "courses"
# - Data stored in a simple JSON file named "courses.json"
# - Endpoints follow /api/courses and /api/courses/<id>
# - Each course has: id, name, description, target_date, status, created_at
# - Includes thorough error handling and helpful comments

from flask import Flask, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# === Configuration ===
# File where all courses will be stored
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'courses.json')

# Allowed status values
ALLOWED_STATUS = {"Not Started", "In Progress", "Completed"}

# === Helper functions (small, focused, easy to read) ===

def ensure_data_file():
    """
    Ensure the data file exists.
    If the file or its directory is missing, create them and initialize with [].
    This makes the app resilient on first run.
    """
    try:
        # Create directory if needed (though we store file in project root here)
        dirpath = os.path.dirname(DATA_FILE)
        if dirpath and not os.path.exists(dirpath):
            os.makedirs(dirpath, exist_ok=True)

        # Create the file with an empty list if it doesn't exist
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'w') as f:
                json.dump([], f)
    except Exception as e:
        # In a real app you might log this
        print(f"Error ensuring data file: {e}")

def load_courses():
    """
    Read and return the list of courses from the JSON file.
    If the file is missing or corrupted, return an empty list gracefully.
    """
    ensure_data_file()
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            else:
                return []
    except json.JSONDecodeError:
        # Corrupted JSON; reset to empty list
        return []
    except Exception as e:
        # File read error
        print(f"Error reading data file: {e}")
        raise

def save_courses(courses):
    """
    Persist the given list of courses to the JSON file.
    """
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(courses, f, indent=2)
    except Exception as e:
        print(f"Error writing data file: {e}")
        raise

def next_id(courses):
    """
    Compute the next auto-generated ID (starting from 1).
    """
    if not courses:
        return 1
    return max((course.get('id', 0) for course in courses)) + 1

def find_course(courses, course_id):
    """
    Find and return a course by its ID, or None if not found.
    """
    for c in courses:
        if c.get('id') == course_id:
            return c
    return None

def is_valid_date(date_str):
    """
    Validate date in YYYY-MM-DD format.
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False

def is_valid_status(status):
    """
    Validate status value against allowed statuses.
    """
    return status in ALLOWED_STATUS

# === API Endpoints ===

# POST /api/courses
@app.route('/api/courses', methods=['POST'])
def create_course():
    """
    Create a new course.
    Required fields: name, description, target_date, status
    target_date must be in YYYY-MM-DD format.
    status must be one of Not Started, In Progress, Completed.
    """
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required = ['name', 'description', 'target_date', 'status']
    missing = [field for field in required if field not in data or data[field] == '']
    if missing:
        return jsonify({"error": f"Missing required field(s): {', '.join(missing)}"}), 400

    if not is_valid_date(data['target_date']):
        return jsonify({"error": "Invalid target_date. Use format YYYY-MM-DD."}), 400

    if not is_valid_status(data['status']):
        return jsonify({"error": "Invalid status. Allowed: Not Started, In Progress, Completed"}), 400

    try:
        courses = load_courses()
        new_course = {
            'id': next_id(courses),
            'name': data['name'],
            'description': data['description'],
            'target_date': data['target_date'],
            'status': data['status'],
            'created_at': datetime.utcnow().isoformat() + 'Z'
        }
        courses.append(new_course)
        save_courses(courses)
        return jsonify(new_course), 201
    except Exception as e:
        return jsonify({"error": f"Failed to create course: {e}"}), 500

# GET /api/courses
@app.route('/api/courses', methods=['GET'])
def get_all_courses():
    """
    Retrieve all courses.
    """
    try:
        courses = load_courses()
        return jsonify(courses), 200
    except Exception as e:
        return jsonify({"error": f"Failed to read data file: {e}"}), 500

# GET /api/courses/<id>
@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """
    Retrieve a single course by its ID.
    """
    try:
        courses = load_courses()
        course = find_course(courses, course_id)
        if not course:
            return jsonify({"error": "Course not found"}), 404
        return jsonify(course), 200
    except Exception as e:
        return jsonify({"error": f"Failed to read data file: {e}"}), 500

# PUT /api/courses/<id>
@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    """
    Update (replace) an existing course.
    All fields must be provided (name, description, target_date, status).
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required = ['name', 'description', 'target_date', 'status']
    missing = [field for field in required if field not in data or data[field] == '']
    if missing:
        return jsonify({"error": f"Missing required field(s): {', '.join(missing)}"}), 400

    if not is_valid_date(data['target_date']):
        return jsonify({"error": "Invalid target_date. Use format YYYY-MM-DD."}), 400

    if not is_valid_status(data['status']):
        return jsonify({"error": "Invalid status. Allowed: Not Started, In Progress, Completed"}), 400

    try:
        courses = load_courses()
        existing = find_course(courses, course_id)
        if not existing:
            return jsonify({"error": "Course not found"}), 404

        updated = {
            'id': course_id,
            'name': data['name'],
            'description': data['description'],
            'target_date': data['target_date'],
            'status': data['status'],
            # Preserve original created_at
            'created_at': existing.get('created_at', datetime.utcnow().isoformat() + 'Z')
        }

        idx = courses.index(existing)
        courses[idx] = updated
        save_courses(courses)
        return jsonify(updated), 200
    except Exception as e:
        return jsonify({"error": f"Failed to update course: {e}"}), 500

# PATCH /api/courses/<id>
@app.route('/api/courses/<int:course_id>', methods=['PATCH'])
def patch_course(course_id):
    """
    Partially update a course.
    Accepts any subset of: name, description, target_date, status
    If status or date are provided, they must be valid.
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    allowed_fields = {"name", "description", "target_date", "status"}
    if not any(field in data for field in allowed_fields):
        return jsonify({"error": "No valid fields provided for patch"}), 400

    try:
        courses = load_courses()
        course = find_course(courses, course_id)
        if not course:
            return jsonify({"error": "Course not found"}), 404

        # Apply updates with validation where needed
        if 'name' in data and data['name'] != '':
            course['name'] = data['name']
        if 'description' in data:
            course['description'] = data['description']
        if 'target_date' in data:
            if not is_valid_date(data['target_date']):
                return jsonify({"error": "Invalid target_date. Use format YYYY-MM-DD."}), 400
            course['target_date'] = data['target_date']
        if 'status' in data:
            if not is_valid_status(data['status']):
                return jsonify({"error": "Invalid status. Allowed: Not Started, In Progress, Completed"}), 400
            course['status'] = data['status']

        save_courses(courses)
        return jsonify(course), 200
    except Exception as e:
        return jsonify({"error": f"Failed to patch course: {e}"}), 500

# DELETE /api/courses/<id>
@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    """
    Delete a course by its ID.
    """
    try:
        courses = load_courses()
        course = find_course(courses, course_id)
        if not course:
            return jsonify({"error": "Course not found"}), 404

        courses.remove(course)
        save_courses(courses)
        return jsonify({"message": f"Course {course_id} deleted"}), 200
    except Exception as e:
        return jsonify({"error": f"Failed to delete course: {e}"}), 500

# === Run the app ===

if __name__ == '__main__':
    # Ensure data file exists on startup
    ensure_data_file()

    # Run the Flask development server
    # Note: In production, use a proper WSGI server (gunicorn, etc.)
    app.run(host='0.0.0.0', port=5000, debug=True)