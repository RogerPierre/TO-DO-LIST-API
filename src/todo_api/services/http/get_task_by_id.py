from fastapi import HTTPException

from todo_api.repository.in_memory_db import db


#serviço http de get pelo id
def GetTaskById(id:int): 
    for task in db:
        if task.id==id:
            return task
    raise HTTPException(
                status_code=404,
                detail="Tarefa não encontrada."
            )     
    