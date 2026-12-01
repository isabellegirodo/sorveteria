from models.models import Usuario
from main import bcrypt_context
from jose import jwt
from datetime import datetime, timedelta, timezone
from main import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

def autenticar_usuario(email, senha, sessao):
    usuario = sessao.query(Usuario).filter(Usuario.email==email).first()
    if not usuario:
        return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False
    return usuario

def criar_token_usuario(id_usuario: int, duracao_token=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dict_info_usuario = {"sub": str(id_usuario), "exp": data_expiracao}
    jwt_codificado = jwt.encode(dict_info_usuario, SECRET_KEY, ALGORITHM)
    return jwt_codificado
