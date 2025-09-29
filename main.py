from tabelas import Usuario, Pet, SessionLocal
from sqlalchemy.exc import SQLAlchemyError

def criar_novo_usuario_e_pet(
    nome_usuario: str,
    nome_pet: str,
    email:str,
    senha_hash: str,
    porte: str):

    session = SessionLocal()
    
    
    try:
        usuario = Usuario(nome=nome_usuario, email=email, senha_hash=senha_hash)

        session.add(usuario)
        session.flush()

        pet = Pet(id_usuario=usuario.id, nome=nome_pet, porte=porte)

        session.add(pet)
        session.commit()
        session.refresh(usuario)
        session.refresh(pet)
        return {"usuario": usuario.nome, "usuario_id": usuario.id, "pet": pet.nome, "pet_id": pet.id}
    except SQLAlchemyError as e:
        session.rollback()
        raise

    finally:
        session.close()