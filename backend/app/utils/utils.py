
from argon2 import PasswordHasher 
from pathlib import Path
from secrets import token_hex

def src(f:str):
    "funcntion helps to locate logging-messages source(where log msg came from)"    
    x = Path(f)
    return f"{x.parent.name}: {x.name}"


def hash_pwd(pwd:str)-> str:return PasswordHasher().hash(pwd)

def check_pwd(hash: str, pwd:str)-> bool: return PasswordHasher().verify(hash, pwd)