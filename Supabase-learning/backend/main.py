from fastapi import FastAPI, HTTPException, HTTPException
from app.supabase_client import supabase
from pydantic import BaseModel

app = FastAPI()

class SignupRequest(BaseModel):
    email: str
    password: str

@app.get("/")
async def root():
    return {"message": "Backend working"}

@app.get("/test")
async def test():
    return {
        "supabase": "connected"
    }

@app.post("/signup")
async def signup(data: SignupRequest):
    try:
        response = supabase.auth.sign_up({
            "email": data.email,
            "password": data.password
        })

        return {
            "user": response.user.email if response.user else None,
            "message": "Signup successful"
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )