# Employee Management REST API 

A simple REST API build using Python and Flask to manage employee records.

## Feature

- Add Employee
- View All Employees
- View Employee by ID
- Update Employee Details
- Delete Employee
- Data stored in jSON
- Dockerized Application

## Technologies Used

- Python 3
- Flask
- Docker 
- Ubuntu Linux
- Git & GitHub

## Project Structure

```

employee-management/
|-- app.py
|-- employees.json
|-- requirements.txt
|-- Dockerfile
|-- README.md
|-- .dockerignore
```
## API Endpoints

### Home

```

GET /
```

### GET All Employees

```

GET /employees
```

### GET Employee By ID
 
```

GET /employees/<id>
```

### Add Employee

```

POST /employees
```

Example JSON

```json
{
   "id": 1,
   "name": "Greeshma H",
   "departments": "Cloud"
}
```

### Update Employee

```

PUT /employees/<id>
```


### Delete Employee

```

DELETE /employees/<id>
```

## Docker

Build the image 

```bash 
docker build -t employee-management:v1 .
```

Run the container

```bash
docker run -d -p 5000:5000 --name employee-api employee-management:v1
```

