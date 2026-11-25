# Заметки

Простой сайт на Flask, заметки хранятся в PostgreSQL. Первая практика: Dockerfile и docker compose.

## Запуск

Скопировать `.env.example` в `.env` и поменять пароль:

```
cp .env.example .env
```

Потом:

```
docker compose up --build
```

Сайт откроется на http://localhost:8000

Остановить: `docker compose down`. Заметки лежат в volume `pgdata` и после перезапуска остаются.
Чтобы удалить вместе с данными: `docker compose down -v`.

## Что где

- `app.py` - сам сайт
- `Dockerfile` - образ для сайта
- `docker-compose.yml` - сайт + postgres
- `.env` - настройки базы, в гит не попадает
