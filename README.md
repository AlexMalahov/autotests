# Auth API Autotests

[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](https://github.com/AlexMalahov/autotests/actions)
![python](https://img.shields.io/badge/python-3.11-blue)
![pytest](https://img.shields.io/badge/pytest-8.x-0A9EDC)
![tests](https://img.shields.io/badge/tests-315-brightgreen)

Автотесты API сервиса аутентификации и ролей (FastAPI): pytest + requests, контрактные проверки,
негативные сценарии, очистка тестовых данных и прогоны в GitHub Actions.

**Что проверяем:** авторизация, access/refresh-токены, подтверждение доступа, роли и права,
сервисы, identities (internal API).

---

## Что покрыто

| Блок | Файлы | ~Тестов |
|---|---|---|
| **Auth** | `tests/test_auth/` | 40 |
| **Roles** | `tests/test_roles/` | 92 |
| **Perms** | `tests/test_perms/` | 76 |
| **Services** | `tests/test_services/` | 64 |
| **Identities** | `tests/test_identities/` | 43 |
| **Итого** | | **~315** |

Проверки размечаются маркерами:

- `@pytest.mark.smoke` — быстрые критичные проверки;
- `@pytest.mark.negative` — негативные сценарии;
- `@pytest.mark.roles / perms / services / auth / identities` — по блокам;
- `@pytest.mark.known_bug` — тесты, фиксирующие известные дефекты.

## Стек

- Python 3.11, pytest, requests
- pytest-html (HTML-отчёты), pytest-xdist (параллельный прогон), pytest-timeout
- Faker (тестовые данные), python-dotenv (конфигурация)
- GitHub Actions (матрица: smoke / negative / полный прогон)

## Структура

```
autotests/
├── config/settings.py          # конфигурация из .env
├── tests/
│   ├── conftest.py             # общие фикстуры: клиент, токены, фабрики
│   ├── api/
│   │   ├── client.py           # HTTP-клиент с логированием запросов
│   │   └── endpoints.py        # все эндпоинты в одном месте
│   ├── data/                   # константы и фабрики тестовых данных
│   ├── models/schemas.py       # pydantic-схемы ответов
│   ├── test_auth/
│   ├── test_roles/
│   ├── test_perms/
│   ├── test_services/
│   └── test_identities/
├── utils/
│   ├── logger.py               # единый логгер (консоль + logs/tests.log)
│   ├── helpers.py              # генераторы случайных данных
│   └── cleanup_db.py           # очистка тестовых сущностей
├── pytest.ini
├── requirements.txt
└── .env.example
```

## Быстрый старт

```bash
python -m venv venv
source venv/bin/activate        # Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env            # Windows: Copy-Item .env.example .env
```

Заполните `.env`:

| Переменная | Назначение |
|---|---|
| `BASE_URL` | адрес тестируемого API |
| `AUTH_API_KEY` | API-ключ тестового окружения |
| `TEST_USER_EMAIL`, `TEST_USER_PASSWORD` | учётка для получения Bearer-токена |
| `COMPANY_UUID` | компания, в рамках которой создаются сущности |
| `ROLE_*_UUID` | UUID ролей для сценариев с правами |
| `HTTP_TIMEOUT` | таймаут запросов, по умолчанию 30 с |

## Запуск

```bash
pytest                              # все тесты
pytest -m smoke                     # только smoke
pytest -m negative                  # негативные сценарии
pytest tests/test_roles -v          # конкретный блок
pytest -n 4                         # параллельный прогон
pytest --html=reports/html/report.html --self-contained-html
```

## Отчёты и логи

- HTML-отчёт: `reports/html/report.html`
- Логи: `logs/pytest.log` (pytest) и `logs/tests.log` (HTTP-клиент)

## Тестовые данные и очистка

Все создаваемые сущности помечаются префиксом `QA_` и доменом `@example.com`, чтобы их нельзя было
спутать с реальными данными. Очистка:

```bash
$env:CLEANUP_AFTER_SESSION="1"   # автоочистка после прогона
pytest

python -m utils.cleanup_db --dry-run   # посмотреть, что будет удалено
python -m utils.cleanup_db             # удалить
```

## CI

`.github/workflows/tests.yml` — три параллельных сьюта (smoke, полный прогон без negative, negative),
HTML-отчёты сохраняются артефактами. Секреты окружения задаются в GitHub Secrets (`AUTH_*`).

## Найденные дефекты

Автотесты зафиксировали три дефекта API (описания — в истории тестов, маркер `known_bug`):

1. **Нестрогая валидация типа в Pydantic** — `{"name": 123}` создаёт роль с `name="123"` вместо 422.
2. **Нет валидации `company_uuid`** при создании identity: принимается случайный UUID, не проверяется
   связка `role_uuid ↔ company_uuid`.
3. **`role_name` в JWT нормализуется в lowercase**, хотя в БД хранится в исходном регистре.
