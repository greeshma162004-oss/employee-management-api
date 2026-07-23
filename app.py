from flask import Flask, request, jsonify
import json

app = Flask(__name__)

try:
    with open("employees.json", "r") as file:
        employees = json.load(file)  
except:
    employees = []

@app.route("/")
def home():
    return "Employee Management API is Running!"

@app.route("/employees",methods=["GET"])
def get_employees():
    return jsonify(employees)

@app.route("/employees", methods=["POST"])
def add_employee():
    employee = request.get_json()
    for emp in employees:
        if emp["id"] == employee["id"]:
            return jsonify({
                "message": "Employee ID already exists"
            }), 409

    employees.append(employee)

    with open("employees.json", "w") as file:
        json.dump(employees, file, indent=4)

    return jsonify({
        "message": "Employee added successfully",
        "employee": employee
    }), 201

@app.route("/employees/<int:id>",methods=["GET"])
def get_employee(id):
    for employee in employees:
            if employee["id"] == id:
                return jsonify(employee)
    return jsonify({"message": "Employee not found"}), 404

@app.route("/employees/<int:id>", methods=["PUT"])
def update_employee(id):
    updated_data = request.get_json()

    for employee in employees:
        if employee["id"] == id:
            employee["name"] = updated_data.get("name",employee["name"])
            employee["department"] = updated_data.get("department", employee["department"])
            
            with open("employees.json", "w") as file:
                json.dump(employees, file, indent=4)

            return jsonify({
                "message":"Employee updated successfully",
                "employee":employee
            })

    return jsonify({"message": "Employee not found"}), 404

@app.route("/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    for employee in employees:
        if employee["id"] == id:
            employees.remove(employee)
            
            with open("employees.json", "w") as file:
                json.dump(employees, file, indent=4)

            return jsonify({"message": "Employee deleted successfully"})

    return jsonify({"message": "Employee not found"}), 404        


if __name__== "__main__":
    app.run(host="0.0.0.0", port=5000)
