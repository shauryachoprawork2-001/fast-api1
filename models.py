from pydantic import BaseModel

class Employee(BaseModel):
    id:int
    name:str
    department:str
    age:int

# we could have defined in the main .py in also but we implement modularity in the code by
#defining them in different files becomwes clean and readable