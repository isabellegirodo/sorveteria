from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

database = create_engine("sqlite:///database/database.db")

Base = declarative_base()
