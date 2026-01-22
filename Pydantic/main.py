from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

data = {
    "email": "abc@mail.ru",
    "bio": None,
    "age": 30
}

class userSchema(BaseModel):
    email: EmailStr
    bio: str | None = Field(max_length=1000)
    age: int = Field(ge=0, le=130)

users=[]

@app.get("/users")
def get_users()-> list[userSchema]:
    return users

@app.post("/users")
def add_user(user: userSchema):
    users.append(user)
    return {"ok": True, "msg": "Юзер добавлен"}

user = userSchema(**data)
