from pydantic import BaseModel,Field,EmailStr


class EmployeeCreate(BaseModel):
    
    name :str=Field(min_length=2,max_length=100)
    age : int = Field(gt=18, le=100)
    departement:str = Field(min_length=2, max_length=50)
    salary:float = Field(ge=0)
    email:EmailStr
    
class EmployeeUpdate(BaseModel):
    name:str=Field(min_length=2, max_length=100)
    age: int = Field(gt=18, le=100)
    department: str = Field(min_length=2, max_length=50)
    salary: float = Field(ge=0)
    email: EmailStr
    
# Schema for API response
class EmployeeResponse(BaseModel):
    emp_id: int
    name: str
    age: int
    department: str
    salary: float
    email: EmailStr