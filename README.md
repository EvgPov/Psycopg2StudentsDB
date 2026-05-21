# PostgreSQL Students Database (psycopg2)

Учебный проект, демонстрирующий продвинутую работу с PostgreSQL через библиотеку **psycopg2**.

### Реализованные возможности
- Полный CRUD для таблицы студентов
- Работа с транзакциями и откатом (rollback)
- Колонка `JSONB` (хранение дополнительных данных)
- Колонка `BYTEA` (работа с бинарными файлами)
- Массовое добавление данных через `COPY` и `execute_values`
- Сравнение производительности разных способов вставки данных
- Чистая архитектура: Repository + Service

### Технологии
- **Python**
- **PostgreSQL**
- **psycopg2**
- Repository Pattern
- JSONB, BYTEA, COPY

### Как запустить
```bash
git clone https://github.com/EvgPov/psycopg2-students-db.git
cd psycopg2-students-db
python main.py
