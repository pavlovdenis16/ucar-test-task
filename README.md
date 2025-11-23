# ucar-test-task

## Локальный запуск приложения
## Не забудьте создать файл .env

```shell
docker compose -f docker-compose.yml -f docker-compose.override.yml up --build
```

## Эндпоинты

### Создать инцидент
POST: /api/incidents/
```json
{
  "text": "string",
  "description": "string",
  "source": "operator",
  "status": "new"
}
```

### Получить инциденты
GET: /api/incidents/?status=

### Обновить частично инцидент
PATCH: /api/incidents/{id}
```json
{
  "status": "new"
}
```