# notification-service

[Русский](#русский) · [English](#english)

---

## Русский

Сервис доставки уведомлений с очередью, retry-логикой и dead-letter хранилищем. Обработка запускается вручную через эндпоинт — без фоновых потоков.

Python 3.12 + Flask, всё в памяти.

### Установка

```bash
pip install -r requirements.txt
cp .env.example .env
```

### Запуск

```bash
# Linux / macOS
PYTHONPATH=src APP_PORT=8103 python -m notification_service.app

# Windows
set PYTHONPATH=src && set APP_PORT=8103 && py -m notification_service.app
```

### Как работает

1. `POST /messages` — добавить сообщение в очередь с каналом (`email`, `sms` и т.д.) и payload
2. `POST /messages/process` — обработать очередь; при ошибке сообщение повторяется до лимита, затем уходит в dead-letter
3. `GET /logs` — журнал статусов всех сообщений

Сообщения, превысившие лимит попыток, попадают в dead-letter и больше не обрабатываются.

### Тесты

```bash
PYTHONPATH=src pytest checks -q
```

---

## English

Message delivery service with a queue, retry logic, and dead-letter storage. Processing is triggered manually via an endpoint — no background threads.

Python 3.12 + Flask, in-memory state.

### Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

### Run

```bash
# Linux / macOS
PYTHONPATH=src APP_PORT=8103 python -m notification_service.app

# Windows
set PYTHONPATH=src && set APP_PORT=8103 && py -m notification_service.app
```

### How it works

1. `POST /messages` — enqueue a message with a channel (`email`, `sms`, etc.) and payload
2. `POST /messages/process` — process the queue; failed messages are retried up to the configured limit, then moved to dead-letter
3. `GET /logs` — view delivery status for all messages

Messages that exceed the retry limit end up in the dead-letter bucket and won't be retried again.

### Tests

```bash
PYTHONPATH=src pytest checks -q
```

### Structure

```
src/notification_service/
    app.py      # routes
    queue.py    # message creation
    worker.py   # retry loop + dead-letter
    logs.py     # status log helpers
checks/
```
