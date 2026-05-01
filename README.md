# Library API MongoDB

FastAPI API для бібліотеки з MongoDB, dependency injection, Limit-Offset пагінацією, фільтрацією та сортуванням.

## Запуск через Docker

```bash
docker compose up --build
```

API буде доступне за адресою:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

## Ендпоінти

- `GET /books?limit=10&offset=0`
- `GET /books/{book_id}`
- `POST /books`
- `DELETE /books/{book_id}` — ідемпотентний

## Фільтрація та сортування

```text
GET /books?status=available&author=Frank&sort_by=title&sort_order=asc&limit=10&offset=0
GET /books?sort_by=year&sort_order=desc
```

## Тести

```bash
pytest
```
