import os
from typing import Annotated
from fastapi import Depends
from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session


load_dotenv()

DB_USER = os.getenv("DATABASE_URL_SYNC")

engine = create_engine(DB_USER, echo=True)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
