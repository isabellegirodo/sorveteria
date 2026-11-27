from sqlalchemy.orm import sessionmaker
from database.database import database

def criar_sessao():
    try:
        Session = sessionmaker(bind=database)
        session = Session()
        yield session
    finally:
        session.close()

