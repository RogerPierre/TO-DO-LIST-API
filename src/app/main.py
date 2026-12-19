from fastapi import FastAPI

from src.app import router as root
from src.app import routerTask

app = FastAPI()


# rota raiz
app.include_router(router=root)

# rota de tarefas
app.include_router(router=routerTask, prefix='/tarefas')
