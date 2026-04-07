package com.projeto.rabbit.producer.service;

import com.projeto.rabbit.producer.config.RabbitMQConfig;
import com.projeto.rabbit.producer.model.MessageRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.stereotype.Service;

@Service
public class MessageService {

    private static final Logger logger = LoggerFactory.getLogger(MessageService.class);

    private final RabbitTemplate rabbitTemplate;

    public MessageService(RabbitTemplate rabbitTemplate) {
        this.rabbitTemplate = rabbitTemplate;
    }

    public void sendMessage(MessageRequest messageRequest) {
        logger.info("Enviando mensagem para a fila '{}': {}", RabbitMQConfig.QUEUE_NAME, messageRequest.getMessage());
        rabbitTemplate.convertAndSend(
                RabbitMQConfig.EXCHANGE_NAME,
                RabbitMQConfig.ROUTING_KEY,
                messageRequest
        );
        logger.info("Mensagem enviada com sucesso.");
    }
}
