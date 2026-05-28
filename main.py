from fastapi import FastAPI, HTTPException

from pydantic import BaseModel

from database.db import get_connection

from auth.hashing import hash_password
from auth.hashing import verify_password
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from fastapi import Header

from auth.jwt_handler import verify_token

from auth.jwt_handler import create_access_token

app = FastAPI()


class User(BaseModel):

    username: str
    password: str


@app.post("/register")
def register(user: User):

    conn = get_connection()

    cursor = conn.cursor()

    hashed_password = hash_password(user.password)

    try:

        cursor.execute(
            """
            INSERT INTO users (username, password)
            VALUES (?, ?)
            """,
            (user.username, hashed_password)
        )

        conn.commit()

        return {
            "message": "User registered successfully"
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    finally:

        conn.close()


@app.post("/login")
def login(user: User):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username = ?
        """,
        (user.username,)
    )

    db_user = cursor.fetchone()

    conn.close()

    if not db_user:

        raise HTTPException(
            status_code=401,
            detail="Invalid username"
        )

    if not verify_password(
        user.password,
        db_user["password"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token(
        {"sub": user.username}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    username = verify_token(token)

    if username is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return username

@app.get("/profile")
def profile(
    current_user: str = Depends(get_current_user)
):

    return {
        "message": f"Welcome {current_user}"
    }
