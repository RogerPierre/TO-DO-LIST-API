from fastapi import FastAPI

from todo_api import router as root
from todo_api import routerTask

app = FastAPI()


# rota raiz
app.include_router(router=root)

# rota de tarefas
app.include_router(router=routerTask, prefix='/tarefas')
