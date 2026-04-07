import threading
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from routers import messages
from services.rabbitmq_consumer import start_consumer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Iniciando consumidor RabbitMQ em background...")
    thread = threading.Thread(target=start_consumer, daemon=True)
    thread.start()
    yield
    logger.info("Encerrando aplicação.")


app = FastAPI(
    title="Consumidor RabbitMQ",
    description="Consumidor de mensagens da fila RabbitMQ com FastAPI",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(messages.router)
