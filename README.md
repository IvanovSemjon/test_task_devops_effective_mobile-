# Effective Mobile — Backend + Nginx (Docker Compose)

Данный проект представляет собой пример развёртывания backend-приложения
с использованием Docker Compose и reverse proxy на базе Nginx.

Архитектура построена по принципу:
клиент → Nginx → Backend-сервис.

Проект демонстрирует базовые DevOps-практики:
контейнеризация, healthcheck, изоляция сети и проксирование.


---

## 📌 Архитектура проекта

```
Client
  |
  v
Nginx (порт 80)
  |
  v
Backend (порт 8080)
```


### Компоненты:

- **Backend**
  - Python HTTP-сервер
  - Запускается в отдельном контейнере
  - Имеет встроенный healthcheck
  - Graceful shutdown

- **Nginx**
  - Используется как reverse proxy
  - Принимает входящие запросы
  - Перенаправляет их в backend

- **Docker Compose**
  - Управляет сервисами
  - Создаёт общую сеть
  - Контролирует порядок запуска


---

## 📁 Структура проекта

```
devops/
├── backend/
│   ├── Dockerfile
│   └── app.py
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
├── .env
├── .env.example
├── .dockerignore
├── .gitignore
└── README.md
```


---

## ⚙️ Требования

Перед запуском необходимо установить:

- Docker (>= 24)
- Docker Compose v2


Проверка:

```bash
docker --version
docker compose version
```

---

## 🔧 Настройка

Скопируйте файл с переменными окружения:

```bash
cp .env.example .env
```

При необходимости отредактируйте `.env`:

```bash
BACKEND_NAME=effective-backend
NGINX_NAME=effective-nginx
NGINX_PORT=80
```

---

## 🚀 Запуск проекта

Перейти в директорию devops:

```bash
cd devops
cp .env.example .env
```


Запустить сервисы:

```bash
docker compose up --build
```


Проверить работу:

```bash
curl http://localhost
```


Ожидаемый ответ:

```
Hello from Effective Mobile!
```

---

## ❤️ Healthcheck

Backend содержит healthcheck, который проверяет доступность сервиса:

```yaml
healthcheck:
  test: ["CMD", "python3", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')"]
  interval: 30s
  timeout: 3s
  retries: 3
  start_period: 10s
```


Nginx запускается только после того, как backend становится healthy.

Это позволяет избежать ошибок при старте системы.

---

## 🔐 Безопасность

В проекте применены базовые меры безопасности:

- Backend запускается не от root
- Используется отдельная сеть Docker
- Минимальный базовый образ (python:slim, nginx:alpine)
- Read-only режим для nginx конфигурации
- Скрытие версии nginx (server_tokens off)
- Ограничение размера запроса (client_max_body_size)
- Graceful shutdown для backend
- Restart policy (unless-stopped)

---

## 🛠 Используемые технологии

- Python 3.13
- Docker
- Docker Compose
- Nginx
- Linux

---

## 📈 Возможные улучшения

В дальнейшем проект можно расширить:

- Добавить HTTPS (Let's Encrypt)
- Логирование в файл/ELK
- Мониторинг (Prometheus + Grafana)
- CI/CD пайплайн
- Kubernetes deployment
- Авторизацию и rate-limit в nginx

---

## 👤 Автор

Семён Иванов
Начинающий backend-разработчик (Python)

Проект выполнен в рамках тестового задания Effective Mobile.
