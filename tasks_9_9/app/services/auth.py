from passlib.context import CryptContext

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    print("TYPE:", type(password))
    print("VALUE:", password)
    print("LENGTH:", len(password) if isinstance(password, str) else "N/A")
    return pwd.verify(password, hashed)