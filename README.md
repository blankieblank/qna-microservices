## Стек

- **Фреймворк:** FastAPI
- **База данных:** PostgreSQL
- **ORM:** SQLAlchemy
- **Миграции:** Alembic
- **Контейнеризация:** Docker, Docker Compose
- **Тестирование:** Pytest

## Запуск проекта

1.  **Установите Docker и Docker Compose.**

2.  **Создайте файл `.env`** в корне проекта (если его нет) по образцу:
    ```
    POSTGRES_USER=user
    POSTGRES_PASSWORD=password
    POSTGRES_DB=qna_db
    ```

3.  **Соберите и запустите контейнеры:**
    ```bash
    docker-compose up --build
    ```

4.  **Done&**
    Сервис будет доступен по адресу `http://localhost:8000`.

## API Документация

После запуска приложения интерактивная документация (Swagger UI) будет доступна по адресу:
[http://localhost:8000/docs](http://localhost:8000/docs)

## Запуск тестов

Чтобы запустить тесты, выполните команду в отдельном терминале:```bash
docker-compose exec app pytest