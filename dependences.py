from models import db
from sqlalchemy.orm import sessionmaker
from passlib.context import CryptContext

brcypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def pegar_sessao():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()