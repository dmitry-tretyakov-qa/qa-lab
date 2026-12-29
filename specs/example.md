# Учебное API: JSONPlaceholder Post

## Эндпоинт
- **Метод:** `GET`
- **URL:** `https://jsonplaceholder.typicode.com/posts/1`
- **Авторизация:** не требуется

## Ожидаемый ответ
- **Статус:** `200 OK`
- **Content-Type:** `application/json`
- **Поля JSON:**
  - `userId` (int)
  - `id` (int, равен `1`)
  - `title` (непустая строка)
  - `body` (непустая строка)
