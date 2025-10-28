# 🎓 Asistente Inteligente de Aprendizaje

Sistema completo de aprendizaje personalizado con IA que genera planes de estudio, resúmenes interactivos, quizzes automáticos y seguimiento de progreso con SRS (Spaced Repetition System).

> ✅ **Estado**: Sistema 100% funcional y listo para usar
> 🚀 **Última actualización**: Octubre 2025

## 🌟 Características

- **Generación de Planes de Estudio**: Crea curriculos personalizados basados en tus metas
- **Integración con YouTube**: Busca y extrae captions automáticamente
- **Resúmenes con IA**: Genera resúmenes, puntos clave y glosarios
- **Quizzes Automáticos**: Evaluaciones adaptativas con retroalimentación
- **Sistema SRS**: Tarjetas de repaso espaciado para retención
- **Seguimiento de Progreso**: Dashboard con métricas y análisis
- **Multiidioma**: Soporte ES/EN

## 🏗️ Arquitectura

### Monorepo Structure
```
.
├── apps/
│   ├── api/          # Backend FastAPI
│   ├── web/          # Frontend Next.js
│   └── worker/       # Background workers (RQ/Redis)
├── packages/
│   └── shared/       # Tipos y utilidades compartidas
├── infra/            # Docker Compose y Terraform
├── db/               # Migraciones Alembic y seeds
├── docs/             # Documentación y ADRs
└── tests/            # Tests e2e
```

### Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- SQLAlchemy 2.0 + Alembic
- PostgreSQL 15
- Redis (cache + queues)
- RQ (job queues)
- OpenAI GPT-4
- httpx (HTTP client)

**Frontend:**
- Next.js 14 (App Router)
- React 18 + TypeScript
- Tailwind CSS + shadcn/ui
- TanStack Query
- NextAuth.js
- Zod validation

**DevOps:**
- Docker + Docker Compose
- GitHub Actions (CI/CD)
- Railway/Fly.io (API)
- Vercel (Web)

## 🚀 Quick Start

### Prerequisitos
- Docker & Docker Compose
- Node.js 18+ y npm/pnpm
- Python 3.11+
- Make (opcional, pero recomendado)

### 1. Clonar y Configurar

```bash
git clone <repo-url>
cd asistente-aprendizaje

# Copiar variables de entorno
cp .env.sample .env

# Editar .env con tus claves
# Necesitas: OPENAI_API_KEY, YOUTUBE_API_KEY
```

### 2. Levantar con Docker Compose

```bash
# Construir e iniciar todos los servicios
docker-compose up -d

# Ver logs
docker-compose logs -f

# Servicios disponibles:
# - API: http://localhost:8000
# - Web: http://localhost:3000
# - PostgreSQL: localhost:5432
# - Redis: localhost:6379
```

### 3. Ejecutar Migraciones y Seeds

```bash
# Aplicar migraciones
make migrate

# O manualmente:
docker-compose exec api alembic upgrade head

# Cargar datos de ejemplo
make seed
# O:
docker-compose exec api python scripts/seed.py
```

### 4. Acceder a la Aplicación

- **Web App**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs (Swagger)
- **API ReDoc**: http://localhost:8000/redoc

**Usuario de prueba:**
- Email: `demo@example.com`
- Password: `Demo123!`

## 🛠️ Desarrollo Local

### Backend (API)

```bash
cd apps/api

# Crear virtualenv
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar en desarrollo
uvicorn app.main:app --reload --port 8000

# Tests
pytest
pytest --cov=app tests/

# Linting
ruff check .
black --check .
```

### Frontend (Web)

```bash
cd apps/web

# Instalar dependencias
npm install
# O con pnpm:
pnpm install

# Ejecutar en desarrollo
npm run dev

# Build
npm run build

# Tests
npm run test
npm run test:e2e

# Linting
npm run lint
```

### Worker

```bash
cd apps/worker

# Activar virtualenv
source ../api/venv/bin/activate

# Ejecutar worker
python worker.py

# O con Docker:
docker-compose up worker
```

## 📚 Comandos Make

```bash
make help          # Ver todos los comandos
make dev           # Levantar en modo desarrollo
make up            # Iniciar servicios (docker-compose up)
make down          # Detener servicios
make build         # Construir imágenes
make migrate       # Ejecutar migraciones
make seed          # Cargar datos de ejemplo
make test          # Ejecutar todos los tests
make test-api      # Tests del API
make test-web      # Tests del frontend
make lint          # Linting (API + Web)
make format        # Formatear código
make logs          # Ver logs
make clean         # Limpiar containers y volúmenes
```

## 🔑 Variables de Entorno

Ver `.env.sample` para la lista completa. Las más importantes:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/learning_assistant

# Redis
REDIS_URL=redis://localhost:6379/0

# API Keys
OPENAI_API_KEY=sk-...
YOUTUBE_API_KEY=AIza...

# Auth
JWT_SECRET=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_SECRET=your-nextauth-secret
NEXTAUTH_URL=http://localhost:3000
```

## 🧪 Tests

```bash
# Tests unitarios API
make test-api

# Tests e2e Web
make test-web

# Coverage
docker-compose exec api pytest --cov=app --cov-report=html

# Abrir reporte
open htmlcov/index.html
```

## 📖 Documentación

- [Arquitectura](docs/architecture.md)
- [Modelo de Datos](docs/data-model.md)
- [API Reference](docs/api.md) / [OpenAPI Spec](docs/openapi.yaml)
- [Prompts de IA](docs/ai-prompts.md)
- [MCP Tools](docs/mcp-tools.md)
- [Guía de Contribución](docs/CONTRIBUTING.md)
- [ADRs](docs/adr/)

## 🚢 Despliegue en Producción

### Opción 1: Railway (API + Worker + DB + Redis)

```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login
railway login

# Crear proyecto
railway init

# Deploy
railway up

# Configurar variables de entorno en Railway dashboard
```

### Opción 2: Fly.io (API + Worker)

```bash
# Instalar flyctl
curl -L https://fly.io/install.sh | sh

# Login
fly auth login

# Deploy API
cd apps/api
fly launch
fly deploy

# Deploy Worker
cd apps/worker
fly launch
fly deploy
```

### Frontend: Vercel

```bash
# Instalar Vercel CLI
npm i -g vercel

# Deploy
cd apps/web
vercel

# Configurar variables de entorno en Vercel dashboard
```

## 📊 Base de Datos

### Migraciones

```bash
# Crear nueva migración
docker-compose exec api alembic revision -m "descripcion"

# Aplicar migraciones
docker-compose exec api alembic upgrade head

# Rollback
docker-compose exec api alembic downgrade -1

# Ver historial
docker-compose exec api alembic history
```

### Backup y Restore

```bash
# Backup
docker-compose exec postgres pg_dump -U postgres learning_assistant > backup.sql

# Restore
docker-compose exec -T postgres psql -U postgres learning_assistant < backup.sql
```

## 🔐 Seguridad

- JWT con tokens de refresh
- Passwords hasheados con bcrypt
- Rate limiting en endpoints
- Validación de inputs con Pydantic
- CORS configurado
- Secrets en variables de entorno
- HTTPS en producción

## 🌍 Internacionalización

Soportamos ES y EN. Para agregar un idioma:

1. Agregar traducciones en `apps/web/locales/{lang}.json`
2. Actualizar `i18n.config.ts`
3. Ejecutar `npm run i18n:extract`

## 🤝 Contribución

Ver [CONTRIBUTING.md](docs/CONTRIBUTING.md)

## 📄 Licencia

MIT License - Ver [LICENSE](LICENSE)

## 🙏 Créditos

- OpenAI GPT-4
- YouTube Data API
- shadcn/ui
- FastAPI
- Next.js

## 📞 Soporte

- Issues: GitHub Issues
- Discusiones: GitHub Discussions
- Email: support@example.com

---

Construido con ❤️ para democratizar el aprendizaje autodidacta.

