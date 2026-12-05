from pydantic import BaseModel,ValidationError

class User(BaseModel):
    id: int 
    name : str
    is_active : bool = True
user = User(id="49",name = "Virat")

print(user.id)
print(user.is_active)
try :
    User(id="abc",name ="Amit")
except ValidationError as e:
    print(e)
