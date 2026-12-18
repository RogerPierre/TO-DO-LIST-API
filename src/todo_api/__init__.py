from .aplication import router, routerTask
from .services.http import DeleteTask, GetTask, GetTaskById, PostTask, PutTask
from .squemas import TaskDB, TaskSquema

__all__ = [
    "DeleteTask",
    "GetTask",
    "GetTaskById",
    "PostTask",
    "PutTask",
    "TaskDB",
    "TaskSquema",
    "main",
    "router",
    "routerTask",
]


def main() -> None:
    print("Hello from to-do-list-api!")
