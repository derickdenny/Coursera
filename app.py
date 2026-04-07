from flask import Flask, request, jsonify, abort
import json
import os

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
DATA_FILE = os.path.join(DATA_DIR, 'courses.json')


def ensure_data_file():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)


def load_data():
    ensure_data_file()
    with open(DATA_FILE, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_data(courses):
    with open(DATA_FILE, 'w') as f:
        json.dump(courses, f, indent=2)


def get_next_id(courses):
    if not courses:
        return 1
    return max(c['id'] for c in courses) + 1


def find_course(courses, course_id):
    for c in courses:
        if c['id'] == course_id:
            return c
    return None


def validate_course(data):
    required = ['course_name', 'description', 'target_completion_date', 'status']
    for key in required:
        if key not in data:
            return False, f"Missing field: {key}"
    if data['status'] not in ['Not Started', 'In Progress', 'Completed']:
        return False, "Invalid status. Allowed: Not Started, In Progress, Completed"
    return True, ""


@app.route('/courses', methods=['GET'])
def list_courses():
    courses = load_data()
    return jsonify(courses), 200


@app.route('/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    courses = load_data()
    course = find_course(courses, course_id)
    if course is None:
        abort(404, description="Course not found")
    return jsonify(course), 200


@app.route('/courses', methods=['POST'])
def create_course():
    data = request.get_json()
    if not data:
        abort(400, description="Invalid JSON")
    ok, msg = validate_course(data)
    if not ok:
        abort(400, description=msg)

    courses = load_data()
    new_id = get_next_id(courses)
    course = {
        'id': new_id,
        'course_name': data['course_name'],
        'description': data['description'],
        'target_completion_date': data['target_completion_date'],
        'status': data['status']
    }
    courses.append(course)
    save_data(courses)
    return jsonify(course), 201


@app.route('/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    data = request.get_json()
    if not data:
        abort(400, description="Invalid JSON")
    ok, msg = validate_course(data)
    if not ok:
        abort(400, description=msg)

    courses = load_data()
    course = find_course(courses, course_id)
    if course is None:
        abort(404, description="Course not found")

    course.update({
        'course_name': data['course_name'],
        'description': data['description'],
        'target_completion_date': data['target_completion_date'],
        'status': data['status']
    })
    save_data(courses)
    return jsonify(course), 200


@app.route('/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    courses = load_data()
    course = find_course(courses, course_id)
    if course is None:
        abort(404, description="Course not found")

    courses = [c for c in courses if c['id'] != course_id]
    save_data(courses)
    return jsonify({'message': 'Course deleted'}), 200


if __name__ == '__main__':
    app.run(debug=True)