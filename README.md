
# Smart Poultry Farming Platform

Modern, simple web system for commercial poultry management.

**Focus Areas**: Flock Health Analytics + Supply Chain Traceability.

## Tech Stack
- Backend: Django 5 + DRF + Channels
- Frontend: React + TypeScript + Tailwind CSS
- Database: PostgreSQL + TimescaleDB
- Deployment: Railway

## Local Development
```bash
docker-compose up --build

**`docker-compose.yml`**
```yaml
version: '3.8'

services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: smart_poultry
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7
    ports:
      - "6379:6379"

  backend:
    build: ./backend
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - ./backend:/app
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    environment:
      - DEBUG=True
      - DATABASE_URL=postgres://postgres:postgres@db:5432/smart_poultry

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend

volumes:
  postgres_data:
