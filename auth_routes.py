from fastapi import APIRouter, Depends, HTTPException
from models import Usuario
from dependences import pegar_sessao, brcypt_context
from schemas import UsuarioSchema
from sqlalchemy.orm import Session

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def home():
    return {"mensagem":"Você acessou a rota de autenticação", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: UsuarioSchema, session = Depends(pegar_sessao)):
    
    usuario = session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()

    if usuario: 
        raise HTTPException(status_code=400, detail="Email do usuario já cadastrado")
    else:
        senha_criptografada = brcypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(nome=usuario_schema.nome, email=usuario_schema.email, senha=senha_criptografada, ativo=usuario_schema.ativo, admin=usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": f"Usuário cadastrado com sucesso {usuario_schema.email}"}
    