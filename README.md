# Api de sorveteria

## API feita em Python e FastApi que permite cadastro de usuários, login e autenticação por tokens JWT em rotas protegidas.

## Tecnologias utilizadas:
- Python
- Fastapi
- SQLAlchemy
- Alembic
- JWT
- Sqlite

## Pré-requisitos:
    1- Python 3.10 ou superior
    2- Git
    3- Pip

## Instalação:
    1- Clone o repositório
    https://github.com/isabellegirodo/sorveteria.git

    2- Entre na pasta do projeto
        cd nome do projeto

    3- Crie um ambiente virtual
        python -m venv venv

    4- Ative o ambiente virtual:
        Windows:
            venv\Scripts\Activate

        Linux/macOS:
            venv/bin/activate

    5- Instalar as dependências
        pip install -r requirements.txt

## Configuração das variáveis de ambiente:
## Crie um arquivo .env na raiz do projeto e configure as seguintes variáveis

SECRET_KEY=sua_chave_secreta  
ALGORITHM=HS256  
ACCESS_TOKEN_EXPIRE_MINUTES=60

## Rodar as migrações do alembic
    alembic upgrade head

### Para iniciar a aplicação, execute:
    uvicorn main:app --reload

### Acessar a documentação interativa do FastaPI
    http://127.0.0.1:8000/docs

### Projeto desenvolvido por __Isabelle Girodo__