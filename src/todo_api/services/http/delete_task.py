from fastapi import HTTPException

from todo_api.repository.in_memory_db import db


# servico para a requisição http delete
def DeleteTask(id:int):
    for i,u in enumerate(db):
        if u.id==id:
            print(u)
            del db[i]
            return
    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada."
    )