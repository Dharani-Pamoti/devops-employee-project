
from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample employee data
employees = [
    {"id": 1, "name": "John", "role": "DevOps Engineer"},
    {"id": 2, "name": "David", "role": "QA Engineer"}
]


# Home page
@app.route("/")
def home():
    return """
    <h1>Employee Management System</h1>
    <h2>Welcome to our DevOps project!</h2>
    <p>Application running successfully.</p>
    <a href="/employees">View Employees</a>
    """


# Get all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)


# Add employee
@app.route("/employees", methods=["POST"])
def add_employee():

    data = request.get_json()

    if not data or not data.get("name") or not data.get("role"):
        return jsonify({"error": "Name and role are required"}), 400

    employee = {
        "id": max((e["id"] for e in employees), default=0) + 1,
        "name": data["name"],
        "role": data["role"]
    }

    employees.append(employee)

    return jsonify(employee), 201


# Health check
@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
