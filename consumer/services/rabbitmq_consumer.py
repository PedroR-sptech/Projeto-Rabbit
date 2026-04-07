import json
import logging
import os
import time

import pika

from services import received_messages, messages_lock

logger = logging.getLogger(__name__)

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", "5672"))
RABBITMQ_USERNAME = os.getenv("RABBITMQ_USERNAME", "guest")
RABBITMQ_PASSWORD = os.getenv("RABBITMQ_PASSWORD", "guest")
QUEUE_NAME = "messages.queue"


def callback(ch, method, properties, body):
    try:
        data = json.loads(body)
        logger.info("Mensagem recebida da fila '%s': %s", QUEUE_NAME, data)
        with messages_lock:
            received_messages.append(data)
        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        logger.error("Erro ao processar mensagem: %s", e)
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)


def start_consumer():
    credentials = pika.PlainCredentials(RABBITMQ_USERNAME, RABBITMQ_PASSWORD)
    parameters = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=RABBITMQ_PORT,
        credentials=credentials,
        heartbeat=600,
        blocked_connection_timeout=300,
    )

    while True:
        try:
            logger.info("Conectando ao RabbitMQ em %s:%d...", RABBITMQ_HOST, RABBITMQ_PORT)
            connection = pika.BlockingConnection(parameters)
            channel = connection.channel()

            channel.queue_declare(queue=QUEUE_NAME, durable=True)
            channel.basic_qos(prefetch_count=1)
            channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)

            logger.info("Aguardando mensagens na fila '%s'. Pressione CTRL+C para sair.", QUEUE_NAME)
            channel.start_consuming()
        except pika.exceptions.AMQPConnectionError as e:
            logger.warning("Falha na conexão com RabbitMQ: %s. Tentando novamente em 5 segundos...", e)
            time.sleep(5)
        except Exception as e:
            logger.error("Erro inesperado no consumidor: %s. Tentando novamente em 5 segundos...", e)
            time.sleep(5)
