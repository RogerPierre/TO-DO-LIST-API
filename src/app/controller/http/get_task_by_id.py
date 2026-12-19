from fastapi import HTTPException

from app.database.in_memory_db import db


# serviço http de get pelo id
def GetTaskById(id: int):
    for task in db:
        if task.id == id:
            return task
    raise HTTPException(status_code=404, detail='Tarefa não encontrada.')
