package com.projeto.rabbit.producer.controller;

import com.projeto.rabbit.producer.model.MessageRequest;
import com.projeto.rabbit.producer.service.MessageService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/messages")
public class MessageController {

    private final MessageService messageService;

    public MessageController(MessageService messageService) {
        this.messageService = messageService;
    }

    @PostMapping
    public ResponseEntity<Map<String, String>> sendMessage(@RequestBody MessageRequest messageRequest) {
        if (messageRequest.getMessage() == null || messageRequest.getMessage().isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "O campo 'message' é obrigatório."));
        }
        messageService.sendMessage(messageRequest);
        return ResponseEntity.ok(Map.of(
                "status", "Mensagem enviada com sucesso",
                "message", messageRequest.getMessage()
        ));
    }
}
