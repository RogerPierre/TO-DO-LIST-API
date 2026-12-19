from fastapi import APIRouter

router = APIRouter()


# rota raiz
@router.get('/')
def raiz():
    return {
        'mensagem': 'Bem-vindo à API de tarefas!',
        'instrucoes': 'Use os endpoints abaixo para gerenciar suas tarefas.',
        'endpoints': {
            'listar_tarefas': 'GET /tarefas/',
            'buscar_tarefa': 'GET /tarefas/{id}',
            'criar_tarefa': 'POST /tarefas/',
            'atualizar_tarefa': 'PUT /tarefas/{id}',
            'excluir_tarefa': 'DELETE /tarefas/{id}',
        },
        'documentacao': {
            'swagger': '/docs',
            'redoc': '/redoc',
        },
    }
