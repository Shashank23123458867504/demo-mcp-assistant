from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )

if __name__ == "__main__":

    password = "admin123"
    
    print(password)         #Debugging 
    print(len(password))

    hashed = hash_password(password)

    print("Hashed Password:", hashed)

    print(
        verify_password(password, hashed)
    )