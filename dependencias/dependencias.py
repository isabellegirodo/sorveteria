from sqlalchemy.orm import sessionmaker, Session
from database.database import database
from jose import jwt, JWTError
from models.models import Usuario
from main import SECRET_KEY, ALGORITHM, oauth2_schema
from fastapi import Depends, HTTPException

def criar_sessao():
    try:
        Session = sessionmaker(bind=database)
        session = Session()
        yield session
    finally:
        session.close()

def verificar_token_usuario(token: str = Depends(oauth2_schema), sessao: Session = Depends(criar_sessao)):
    try:
        dict_info_usuario = jwt.decode(token, SECRET_KEY, ALGORITHM)
        id_usuario = int(dict_info_usuario.get("sub"))
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido, verifique a validade do token")
    
    usuario = sessao.query(Usuario).filter(Usuario.id==id_usuario).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="Acesso inválido. Você está tentando usar um id de um user que não existe")
    return usuario


