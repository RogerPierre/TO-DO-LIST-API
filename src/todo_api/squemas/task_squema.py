from datetime import datetime

from pydantic import BaseModel


# esquemas em pydantic como camada model da aplicação
class TaskSquema(BaseModel):
    titulo: str
    descricao: str
    concluida: bool = False
    tags: list[str]
    data_criacao: datetime = datetime.now()
    data_atualizacao: datetime = datetime.now()


class TaskDB(TaskSquema):
    id: int
