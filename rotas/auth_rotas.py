from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.models import Usuario
from schemas.schemas import UsuarioSchema
from dependencias.dependencias import criar_sessao
from main import bcrypt_context

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

@auth_router.post('/criar_usuario')
async def criar_usuario(usuario_schema: UsuarioSchema, session: Session = Depends(criar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()
    if usuario:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(
            usuario_schema.nome, usuario_schema.email, senha_criptografada, usuario_schema.admin
        )
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": "Usuário criado com sucesso"}

