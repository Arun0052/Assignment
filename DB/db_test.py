from database_config import  session_local
from model import User
from sqlalchemy import Select


def single_user(id:int):
    with session_local() as session:
        user=session.get(User,id)
        return user

print(single_user(1))

def fetch_all_user():
    with session_local() as session:
        smt=Select(User)
        user=session.scalars(smt).all()
        return user


d=fetch_all_user()
print(d)