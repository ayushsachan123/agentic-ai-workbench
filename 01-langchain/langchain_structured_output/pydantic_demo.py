from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str

new_student = {'name': 'Alice'}

student = Student(**new_student)

print(student)