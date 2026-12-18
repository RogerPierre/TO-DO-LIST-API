from datetime import date, datetime

from pydantic import BaseModel, Field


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


class TaskFilterParams(BaseModel):
    concluida: bool | None = Field(
        default=None, title='Concluida', description='Un valor booleano.'
    )
    tag: str | None = Field(
        default=None, title='tag', description='Un valor str.'
    )
    titulo: str | None = Field(
        default=None, title='titulo', description='Un valor str.'
    )
    ordenar_por: str | None = Field(
        default=None, title='campo', description='Un valor str.'
    )
    ordem: str | None = Field(
        default='asc', title='ordem', description='Pode ser asc ou desc'
    )
    pagina: int = Field(
        default=1, title='pagina', description='Um valor inteiro'
    )
    limite: int = Field(
        default=10, title='limite por pagina', description='Um valor inteiro'
    )
    data_inicio: date | None = Field(
        default=None,
        title='data inicio',
        description='Um valor do tipo date(datetime)',
    )
    data_fim: date | None = Field(
        default=None,
        title='data fim',
        description='Um valor do tipo date(datetime)',
    )
