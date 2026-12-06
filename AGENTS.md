# AGENTS.md

Стек: Python 3.14, FastAPI, Jinja2, PostgreSQL 18, Alembic, Bootstrap 5.3.8, Docker Compose.
Запуск: `docker compose up -d`, адрес http://localhost:8080
Сборка образа для разработки: `docker build -t sideseer/mispisit-lab1:0.0.7 .`, затем `docker compose up -d`
Проверка: `pip install -r requirements-dev.txt`, `pytest`, затем сценарий docs/testing.md
Структура: app/ код (routers/ страницы, storage.py запросы к базе, migrations/versions/ миграции, templates/ страницы), tests/ автотесты, docs/ документация.

Правила:
- структуру базы меняют только новой миграцией, старые миграции не правят;
- теги опубликованных образов не перезаписывают, образ собирают для платформы linux/amd64;
- папку backup, пароли и данные заказов в репозиторий не добавляют;
- напрямую в main не коммитят: ветка, затем Pull Request, слияние только по явной просьбе владельца;
- код простой, в стиле существующих файлов, комментарии и тексты интерфейса по-русски, без новых зависимостей без необходимости;
- версия меняется в app/config.py и теге docker-compose.yml и записывается в CHANGELOG.md;
- после изменения кода запускают pytest и проходят сценарий docs/testing.md, документацию обновляют в том же Pull Request;
- в документах не используют длинное тире.

Подробности: docs/development.md, docs/operations.md.
