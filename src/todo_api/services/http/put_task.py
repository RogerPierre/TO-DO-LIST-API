from datetime import datetime

from fastapi import HTTPException

from todo_api.repository.in_memory_db import db
from todo_api.squemas.task_squema import TaskDB, TaskSquema


#serviço http de put
def PutTask(id:int,task:TaskSquema):
    for i,u in enumerate(db):
        if u.id==id:

            Task_updated=TaskDB(id=id,**task.model_dump())
            Task_updated.data_atualizacao=datetime.now()
            db[i]=Task_updated

            return Task_updated

    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada."
    )
        