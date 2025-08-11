from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

Database_url="sqlite:///sqlite.db"

def sqlalchemy_create_engine(Database_url):
    engine =create_engine(Database_url,echo=True)
    return engine

engine=sqlalchemy_create_engine(Database_url)

def session_maker(engine):
    return sessionmaker(bind=engine,expire_on_commit=False)

session_local=session_maker(engine)


def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


