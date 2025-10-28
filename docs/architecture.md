# Arquitectura del Sistema

## Visión General

El Asistente Inteligente de Aprendizaje es una plataforma full-stack que utiliza IA para generar planes de estudio personalizados, proporcionar materiales curados y realizar seguimiento del progreso del estudiante.

## Componentes Principales

### 1. Frontend (Next.js)
- **Framework**: Next.js 14 con App Router
- **UI**: Tailwind CSS + shadcn/ui
- **Estado**: TanStack Query
- **Autenticación**: NextAuth.js
- **Validación**: Zod

**Páginas principales**:
- `/` - Landing page
- `/dashboard` - Dashboard del usuario
- `/goals/new` - Crear nueva meta
- `/plan/[goalId]` - Ver plan generado
- `/lesson/[id]` - Vista de lección
- `/quiz/[id]` - Realizar quiz
- `/review` - Cola de repaso SRS

### 2. Backend (FastAPI)
- **Framework**: FastAPI
- **ORM**: SQLAlchemy 2.0
- **Migraciones**: Alembic
- **Autenticación**: JWT con bcrypt
- **Validación**: Pydantic v2

**Estructura**:
```
app/
├── api/
│   ├── dependencies.py
│   └── v1/
│       ├── endpoints/
│       └── router.py
├── core/
│   ├── config.py
│   ├── database.py
│   ├── security.py
│   └── redis.py
├── models/
├── schemas/
├── services/
│   ├── openai_service.py
│   ├── youtube_service.py
│   └── srs_service.py
└── main.py
```

### 3. Worker (RQ)
- **Queue**: Redis Queue (RQ)
- **Tareas**:
  - Generación de resúmenes con IA
  - Generación de quizzes
  - Indexación de videos de YouTube
  - Programación de repasos SRS

### 4. Base de Datos (PostgreSQL)
**Tablas principales**:
- `users` - Usuarios del sistema
- `goals` - Metas de aprendizaje
- `modules` - Módulos semanales
- `lessons` - Lecciones individuales
- `resources` - Recursos (videos, artículos)
- `summaries` - Resúmenes generados por IA
- `flashcards` - Tarjetas de repaso
- `quizzes` - Quizzes de evaluación
- `questions` - Preguntas de quiz
- `attempts` - Intentos de quiz
- `progress` - Seguimiento de progreso
- `srs_reviews` - Historial de repasos SRS

### 5. Cache (Redis)
**Usos**:
- Cache de respuestas de IA
- Cache de metadatos de YouTube
- Cola de jobs para el worker
- Rate limiting

## Flujo de Datos

### 1. Onboarding y Creación de Meta
```
Usuario → Frontend → API → Database
                           ↓
                      Goal created
```

### 2. Generación de Plan
```
Usuario solicita plan
    ↓
Frontend → API → OpenAI Service
                     ↓
              GPT-4 genera estructura
                     ↓
              YouTube Service busca recursos
                     ↓
              Database guarda plan
                     ↓
              Frontend muestra plan
```

### 3. Generación de Resumen
```
Usuario ve recurso → Frontend solicita resumen
                          ↓
                     API → Worker (async)
                          ↓
                     YouTube Service obtiene captions
                          ↓
                     OpenAI Service genera resumen + flashcards
                          ↓
                     Database guarda resultados
                          ↓
                     Frontend notifica al usuario
```

### 4. Sistema SRS
```
Usuario repasa tarjeta
    ↓
Frontend envía calificación
    ↓
API → SRS Service calcula próximo repaso (SM-2)
    ↓
Database actualiza flashcard
    ↓
Frontend muestra siguiente tarjeta
```

## Integraciones

### OpenAI GPT-4
**Usos**:
1. **Generación de planes**: Estructura curricular completa
2. **Resúmenes**: Extracción de puntos clave y glosario
3. **Generación de quizzes**: Preguntas multinivel con explicaciones
4. **Tutor adaptativo**: Ayuda contextual al estudiante

**Rate Limiting**:
- 500 RPM (requests per minute)
- 90,000 TPM (tokens per minute)

### YouTube Data API v3
**Endpoints usados**:
- `search.list` - Buscar videos
- `videos.list` - Obtener metadatos

**Captions**:
- Se usa `youtube-transcript-api` para obtener subtítulos

### MCP (Model Context Protocol)
Herramientas expuestas:
- `youtube.search` - Buscar videos
- `youtube.get_captions` - Obtener transcripciones
- `youtube.get_metadata` - Obtener metadatos
- `progress.upsert` - Sincronizar progreso

## Seguridad

### Autenticación
- JWT con tokens de acceso (1h) y refresh (30d)
- Passwords hasheados con bcrypt (12 rounds)
- Rotación de tokens

### Autorización
- Middleware de verificación de usuario
- Verificación de ownership en endpoints

### Rate Limiting
- 60 requests/minuto por usuario
- Burst de 100 requests

### Validación
- Pydantic en backend
- Zod en frontend
- Sanitización de inputs

## Escalabilidad

### Horizontal
- API stateless → múltiples instancias detrás de load balancer
- Workers escalables horizontalmente
- Redis cluster para alta disponibilidad

### Vertical
- Connection pooling en PostgreSQL
- Cache agresivo de respuestas IA
- Lazy loading en frontend

### Optimizaciones
- Índices en DB para queries frecuentes
- Compresión de respuestas HTTP
- CDN para assets estáticos
- Paginación en listados

## Monitoreo

### Logs
- Structured logging con loguru
- Niveles: DEBUG, INFO, WARNING, ERROR
- Rotación automática de archivos

### Métricas (opcional)
- Sentry para errores
- PostHog para analytics
- Custom metrics en dashboard

### Health Checks
- `/health` endpoint
- Verificación de DB y Redis
- Alertas automáticas

## Deployment

### Desarrollo
```bash
docker-compose up
```

### Producción
- **API + Worker**: Railway o Fly.io
- **Frontend**: Vercel
- **Database**: PostgreSQL managed (Railway/Supabase)
- **Redis**: Upstash o Redis Cloud

## Decisiones Técnicas (ADRs)

### Por qué FastAPI
- Alto rendimiento (async/await nativo)
- Validación automática con Pydantic
- OpenAPI/Swagger generado automáticamente
- Excelente DX

### Por qué Next.js
- SSR/SSG para SEO
- App Router moderno
- Excelente ecosistema React
- Fácil deploy en Vercel

### Por qué PostgreSQL
- Relaciones complejas entre entidades
- ACID compliant
- JSON support para metadata flexible
- Ecosystem maduro

### Por qué RQ (Redis Queue)
- Simple y confiable
- Integración natural con Redis
- Bueno para jobs de duración media
- Fácil debugging

### Por qué SRS (Spaced Repetition)
- Algoritmo SM-2 probado científicamente
- Mejora retención a largo plazo
- Optimiza tiempo de estudio

## Mejoras Futuras

1. **Real-time**: WebSockets para notificaciones en vivo
2. **Mobile**: App nativa (React Native)
3. **Offline**: PWA con sync cuando reconecta
4. **Social**: Compartir progreso, leaderboards
5. **Gamificación**: Badges, streaks, XP
6. **Multi-modelo**: Soporte para Claude, Gemini
7. **Más fuentes**: Coursera, Udemy, papers académicos
8. **Comunidad**: Foros, grupos de estudio
9. **Certificados**: Al completar goals
10. **API pública**: Para integraciones de terceros

