from datetime import date
from typing import Annotated

from fastapi import APIRouter, Query

from todo_api.services.http import (
    DeleteTask,
    GetTask,
    GetTaskById,
    PostTask,
    PutTask,
)
from todo_api.squemas import TaskSquema

routerTask=APIRouter()

@routerTask.get("/", status_code=200)
def GetAll(
    concluida:Annotated[bool|None,
        Query( title="Concluida",
              description="Un valor booleano."
        )
    ]=None,
    tag:Annotated[str|None,
        Query( title="tag",
                  description="Un valor str."
            )
        ]=None,
    titulo:Annotated[str|None,
        Query( title="titulo",
            description="Un valor str."
            )
        ]=None,
    ordenar_por:Annotated[str|None,
        Query( title="campo",
               description="Un valor str."
            )
        ]=None,
    
    ordem:Annotated[str|None,
        Query( title="ordem",
                description="Pode ser asc ou desc"
            )
        ]="asc",
    pagina:Annotated[int,
                    Query( title="pagina",
                          description="Um valor inteiro"
                    )
                ]=1,
    limite:Annotated[int,
                        Query( title="limite por pagina",
                              description="Um valor inteiro"
                        )
                    ]=10,
    data_inicio:Annotated[date|None,
                        Query( title="data inicio",
                              description="Um valor do tipo date(datetime)"
                        )
                    ]=None,
    data_fim:Annotated[date|None,
                        Query( title="data fim",
                              description="Um valor do tipo date(datetime)"
                        )
                    ]=None
    
):
    return GetTask(concluida=concluida,
                   tag=tag,
                   titulo=titulo,
                   ordenar_por=ordenar_por,
                   ordem=ordem,
                   pagina=pagina,
                   limite=limite,
                   data_inicio=data_inicio,
                   data_fim=data_fim
                )

@routerTask.get("/{id}",status_code=200)
def GetById(id:int):
    return GetTaskById(id)

@routerTask.post("/",status_code=201)
def Post(task:TaskSquema):
    return PostTask(task)
@routerTask.put("/{id}",status_code=200)

def Put(id:int,Task:TaskSquema):
    return PutTask(id=id,task=Task)


@routerTask.delete("/{id}",status_code=204)
def Delete(id:int):
    DeleteTask(id=id)