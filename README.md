# Projeto-Rabbit — Produtor-Consumidor com RabbitMQ

## 👥 Integrantes

| Nome | RA |
|------|----|
| Pedro Rogério Silva | 01242048 |
| Danilo Françoso de Oliveira | 01242065 |

---

## 🎯 Visão Geral

Projeto baseado no padrão **Produtor-Consumidor** utilizando **RabbitMQ** como broker de mensagens:

- **Produtor** → Spring Boot (Java) — expõe endpoint `POST /messages` que publica mensagens na fila
- **Consumidor** → FastAPI (Python) — consome mensagens da fila e as disponibiliza via `GET /messages`
- **RabbitMQ** → broker de mensagens com painel de administração

---

## 🗂️ Estrutura do Projeto

```
Projeto-Rabbit/
├── producer/               # Aplicação Spring Boot (Produtor)
│   ├── src/
│   │   └── main/
│   │       ├── java/com/projeto/rabbit/producer/
│   │       │   ├── config/         # Configuração RabbitMQ
│   │       │   ├── controller/     # REST Controller
│   │       │   ├── model/          # Modelos de dados
│   │       │   └── service/        # Lógica de negócio
│   │       └── resources/
│   │           └── application.properties
│   ├── Dockerfile
│   └── pom.xml
├── consumer/               # Aplicação FastAPI (Consumidor)
│   ├── routers/            # Rotas FastAPI
│   ├── services/           # Serviço de consumo RabbitMQ
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## ▶️ Como subir o ambiente

### Pré-requisitos

- [Docker](https://www.docker.com/) instalado
- [Docker Compose](https://docs.docker.com/compose/) instalado

### Subindo todos os serviços

```bash
docker compose up -d
```

Este comando irá subir:
1. **RabbitMQ** — broker de mensagens (porta `5672`) com painel de administração (porta `15672`)
2. **Produtor** — Spring Boot (porta `8080`)
3. **Consumidor** — FastAPI (porta `8000`)

> O produtor e o consumidor aguardam o RabbitMQ estar saudável antes de iniciar.

### Verificar status dos serviços

```bash
docker compose ps
```

### Ver logs dos serviços

```bash
# Logs de todos os serviços
docker compose logs -f

# Logs do produtor
docker compose logs -f producer

# Logs do consumidor
docker compose logs -f consumer
```

---

## 🚀 Como testar o Produtor

### Endpoint

```
POST http://localhost:8080/messages
```

### Headers

```
Content-Type: application/json
```

### Exemplo de JSON

```json
{
  "message": "Teste de mensagem"
}
```

### Exemplo com cURL

```bash
curl -X POST http://localhost:8080/messages \
  -H "Content-Type: application/json" \
  -d '{"message": "Teste de mensagem"}'
```

### Retorno esperado

```json
{
  "status": "Mensagem enviada com sucesso",
  "message": "Teste de mensagem"
}
```

---

## 📥 Consumidor

### Endpoint

```
GET http://localhost:8000/messages
```

### Exemplo com cURL

```bash
curl http://localhost:8000/messages
```

### Exemplo de retorno esperado

```json
[
  {
    "message": "Teste de mensagem"
  }
]
```

> O consumidor armazena as mensagens em memória. Cada mensagem publicada pelo produtor aparecerá nessa lista após ser consumida da fila.

---

## ✅ Como validar

1. Suba o ambiente:
   ```bash
   docker compose up -d
   ```

2. Envie uma mensagem via POST:
   ```bash
   curl -X POST http://localhost:8080/messages \
     -H "Content-Type: application/json" \
     -d '{"message": "Olá, RabbitMQ!"}'
   ```

3. Verifique se a mensagem foi recebida pelo consumidor:
   ```bash
   curl http://localhost:8000/messages
   ```

4. (Opcional) Acesse o painel de administração do RabbitMQ:
   - URL: http://localhost:15672
   - Usuário: `guest`
   - Senha: `guest`

---

## 💡 Extras

- **Logs detalhados**: produtor e consumidor logam o envio e recebimento de mensagens
- **Tratamento de erros**: o consumidor trata erros de conexão e de processamento de mensagens, com reconexão automática
- **Validação de entrada**: o produtor valida se o campo `message` foi informado
- **Health check**: o docker-compose verifica se o RabbitMQ está saudável antes de iniciar os outros serviços
- **Documentação interativa**: FastAPI disponibiliza Swagger em http://localhost:8000/docs

---

## 📨 Configuração de Filas

| Parâmetro | Valor |
|-----------|-------|
| Queue | `messages.queue` |
| Exchange | `messages.exchange` |
| Routing Key | `messages.routingKey` |
| Exchange Type | `direct` |