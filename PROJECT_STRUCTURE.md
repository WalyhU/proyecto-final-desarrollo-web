# 📁 Estructura del Proyecto

```
asistente-aprendizaje/
│
├── .github/
│   └── workflows/
│       └── ci.yml                     # GitHub Actions CI/CD
│
├── apps/
│   ├── api/                           # Backend FastAPI
│   │   ├── alembic/                   # Migraciones de base de datos
│   │   │   ├── versions/
│   │   │   │   └── 001_initial_schema.py
│   │   │   ├── env.py
│   │   │   └── script.py.mako
│   │   ├── app/
│   │   │   ├── api/                   # API routes
│   │   │   │   ├── dependencies.py
│   │   │   │   └── v1/
│   │   │   │       ├── endpoints/
│   │   │   │       │   ├── auth.py
│   │   │   │       │   ├── goals.py
│   │   │   │       │   ├── mcp.py
│   │   │   │       │   ├── planner.py
│   │   │   │       │   ├── progress.py
│   │   │   │       │   ├── quizzes.py
│   │   │   │       │   ├── resources.py
│   │   │   │       │   ├── srs.py
│   │   │   │       │   └── users.py
│   │   │   │       └── router.py
│   │   │   ├── core/                  # Configuración core
│   │   │   │   ├── config.py
│   │   │   │   ├── database.py
│   │   │   │   ├── logging.py
│   │   │   │   ├── redis.py
│   │   │   │   └── security.py
│   │   │   ├── models/                # Modelos SQLAlchemy
│   │   │   │   ├── curriculum.py
│   │   │   │   ├── flashcard.py
│   │   │   │   ├── goal.py
│   │   │   │   ├── integration.py
│   │   │   │   ├── progress.py
│   │   │   │   ├── quiz.py
│   │   │   │   ├── resource.py
│   │   │   │   └── user.py
│   │   │   ├── schemas/               # Esquemas Pydantic
│   │   │   │   ├── curriculum.py
│   │   │   │   ├── flashcard.py
│   │   │   │   ├── goal.py
│   │   │   │   ├── planner.py
│   │   │   │   ├── progress.py
│   │   │   │   ├── quiz.py
│   │   │   │   ├── resource.py
│   │   │   │   └── user.py
│   │   │   ├── services/              # Lógica de negocio
│   │   │   │   ├── openai_service.py
│   │   │   │   ├── srs_service.py
│   │   │   │   └── youtube_service.py
│   │   │   └── main.py                # App entry point
│   │   ├── scripts/
│   │   │   └── seed.py                # Script de seed
│   │   ├── tests/
│   │   │   ├── conftest.py
│   │   │   ├── test_auth.py
│   │   │   └── test_goals.py
│   │   ├── alembic.ini
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   ├── web/                           # Frontend Next.js
│   │   ├── public/
│   │   ├── src/
│   │   │   ├── app/
│   │   │   │   ├── dashboard/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── globals.css
│   │   │   │   ├── layout.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── components/
│   │   │   │   ├── providers.tsx
│   │   │   │   └── ui/
│   │   │   │       ├── button.tsx
│   │   │   │       ├── card.tsx
│   │   │   │       └── toaster.tsx
│   │   │   ├── lib/
│   │   │   │   ├── api.ts            # API client
│   │   │   │   └── utils.ts
│   │   │   └── types/
│   │   ├── .eslintrc.json
│   │   ├── Dockerfile
│   │   ├── next.config.js
│   │   ├── package.json
│   │   ├── postcss.config.js
│   │   ├── tailwind.config.ts
│   │   └── tsconfig.json
│   │
│   └── worker/                        # Background worker
│       ├── tasks.py
│       ├── worker.py
│       ├── Dockerfile
│       └── requirements.txt
│
├── packages/
│   └── shared/                        # Tipos y utilidades compartidas
│       └── (placeholder)
│
├── docs/                              # Documentación
│   ├── architecture.md                # Arquitectura del sistema
│   ├── CONTRIBUTING.md                # Guía de contribución
│   ├── openapi.yaml                   # Especificación OpenAPI
│   └── postman_collection.json        # Colección Postman
│
├── infra/                             # Infraestructura
│   └── (placeholder para Terraform)
│
├── .env.sample                        # Plantilla de variables de entorno
├── .gitignore
├── docker-compose.yml                 # Orquestación local
├── Makefile                           # Comandos útiles
├── package.json                       # Root package.json
├── README.md                          # Documentación principal
├── DEPLOYMENT.md                      # Guía de despliegue
└── PROJECT_STRUCTURE.md               # Este archivo

```

## 📦 Componentes Principales

### Backend API (`apps/api/`)
- **FastAPI**: Framework web moderno y rápido
- **SQLAlchemy**: ORM para PostgreSQL
- **Alembic**: Migraciones de base de datos
- **Pydantic**: Validación de datos
- **JWT**: Autenticación
- **Redis**: Cache y colas de jobs

### Frontend Web (`apps/web/`)
- **Next.js 14**: Framework React con App Router
- **TypeScript**: Type safety
- **Tailwind CSS**: Styling utility-first
- **shadcn/ui**: Componentes UI accesibles
- **TanStack Query**: Estado del servidor
- **NextAuth**: Autenticación

### Worker (`apps/worker/`)
- **RQ (Redis Queue)**: Sistema de colas
- **Background tasks**: Generación de resúmenes, quizzes, etc.

### Documentación (`docs/`)
- **OpenAPI**: Especificación de la API
- **Postman**: Colección de requests
- **Architecture**: Diagramas y explicaciones
- **Contributing**: Guía para contribuidores

## 🔑 Archivos Clave

| Archivo | Descripción |
|---------|-------------|
| `docker-compose.yml` | Orquestación de servicios locales |
| `Makefile` | Comandos útiles para desarrollo |
| `.env.sample` | Plantilla de variables de entorno |
| `alembic.ini` | Configuración de migraciones |
| `requirements.txt` | Dependencias de Python |
| `package.json` | Dependencias de Node.js |
| `tsconfig.json` | Configuración de TypeScript |
| `tailwind.config.ts` | Configuración de Tailwind CSS |

## 🚀 Flujo de Datos

```
Usuario → Frontend (Next.js)
    ↓
    HTTP/REST
    ↓
Backend API (FastAPI)
    ↓
    ├─→ Database (PostgreSQL)
    ├─→ Cache (Redis)
    ├─→ OpenAI API
    ├─→ YouTube API
    └─→ Job Queue → Worker
```

## 🧪 Tests

```
apps/api/tests/
├── conftest.py          # Fixtures compartidos
├── test_auth.py         # Tests de autenticación
├── test_goals.py        # Tests de goals
└── ...                  # Más tests

apps/web/
└── (tests con Jest/Playwright)
```

## 📊 Base de Datos

Ver `apps/api/app/models/` para los modelos completos.

**Principales tablas**:
- users
- goals
- skills
- modules
- lessons
- resources
- summaries
- flashcards
- srs_reviews
- quizzes
- questions
- attempts
- progress
- integrations
- youtube_catalog

## 🔧 Configuración

Variables de entorno críticas:

```env
# Database
DATABASE_URL=postgresql://...

# Redis
REDIS_URL=redis://...

# OpenAI
OPENAI_API_KEY=sk-...

# YouTube
YOUTUBE_API_KEY=AIza...

# Auth
JWT_SECRET=...
NEXTAUTH_SECRET=...
```

## 📚 Recursos Adicionales

- [README.md](README.md) - Documentación principal
- [architecture.md](docs/architecture.md) - Arquitectura detallada
- [DEPLOYMENT.md](DEPLOYMENT.md) - Guía de despliegue
- [CONTRIBUTING.md](docs/CONTRIBUTING.md) - Cómo contribuir

---

Para más información, consulta el [README principal](README.md).

