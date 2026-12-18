from typing import Annotated

from fastapi import APIRouter, Query

from todo_api.services.http import (
    DeleteTask,
    GetTask,
    GetTaskById,
    PostTask,
    PutTask,
)
from todo_api.squemas import TaskFilterParams, TaskSquema

routerTask = APIRouter()


@routerTask.get('/', status_code=200)
def GetAll(filtros: Annotated[TaskFilterParams, Query()]):
    return GetTask(filtros)


@routerTask.get('/{id}', status_code=200)
def GetById(id: int):
    return GetTaskById(id)


@routerTask.post('/', status_code=201)
def Post(task: TaskSquema):
    return PostTask(task)


@routerTask.put('/{id}', status_code=200)
def Put(id: int, Task: TaskSquema):
    return PutTask(id=id, task=Task)


@routerTask.delete('/{id}', status_code=204)
def Delete(id: int):
    DeleteTask(id=id)
