from fastapi import FastAPI

from app import router as root
from app import routerTask

app = FastAPI()


# rota raiz
app.include_router(router=root)

# rota de tarefas
app.include_router(router=routerTask, prefix='/tarefas')
