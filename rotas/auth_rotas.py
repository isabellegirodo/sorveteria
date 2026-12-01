from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.models import Usuario
from schemas.schemas import UsuarioSchema, LoginSchema
from dependencias.dependencias import criar_sessao
from main import bcrypt_context
from funcoes_auxiliares.funcoes_auxiliares import autenticar_usuario, criar_token_usuario
from datetime import timedelta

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

@auth_router.post('/login')
async def login(login_schema: LoginSchema, sessao: Session = Depends(criar_sessao)):
    usuario = autenticar_usuario(login_schema.email, login_schema.senha, sessao)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuário não existe ou credenciais inválidas")
    else:
        access_token = criar_token_usuario(usuario.id)
        refresh_token = criar_token_usuario(usuario.id, duracao_token=timedelta(days=7))
        return {
            "acccess_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer"
        }

