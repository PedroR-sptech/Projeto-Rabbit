from fastapi import APIRouter
from typing import List

from services import received_messages, messages_lock

router = APIRouter(prefix="/messages", tags=["messages"])


@router.get("", response_model=List[dict])
def get_messages():
    """Retorna todas as mensagens consumidas da fila RabbitMQ."""
    with messages_lock:
        return list(received_messages)
