from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

# In-memory database
db: dict[int, "Employee"] = {}

class Employee(BaseModel):
    id: int
    name: str
    role: str

mcp_server = FastMCP()

@mcp_server.tool()
def create_employee(id: int, name: str, role: str) -> Employee:
    """Creates a new employee."""
    if id in db:
        # In a real app, you'd raise an exception
        # For this example, we'll just return the existing one
        return db[id]
    employee = Employee(id=id, name=name, role=role)
    db[employee.id] = employee
    return employee

@mcp_server.tool()
def read_employee(employee_id: int) -> Employee:
    """Reads an employee by ID."""
    if employee_id not in db:
        raise ValueError("Employee not found")
    return db[employee_id]

@mcp_server.tool()
def read_employees() -> list[Employee]:
    """Reads all employees."""
    return list(db.values())

@mcp_server.tool()
def update_employee(employee_id: int, name: str, role: str) -> Employee:
    """Updates an employee."""
    if employee_id not in db:
        raise ValueError("Employee not found")
    employee = Employee(id=employee_id, name=name, role=role)
    db[employee_id] = employee
    return employee

@mcp_server.tool()
def delete_employee(employee_id: int) -> dict:
    """Deletes an employee."""
    if employee_id not in db:
        raise ValueError("Employee not found")
    del db[employee_id]
    return {"message": "Employee deleted"}

if __name__ == "__main__":
    mcp_server.run(transport="streamable-http")