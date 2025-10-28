# 🧠 Asistente Inteligente de Aprendizaje - Arquitectura Técnica

## 📋 Índice
1. [Visión General](#-visión-general)
2. [Arquitectura del Sistema](#-arquitectura-del-sistema)
3. [Flujo de Datos](#-flujo-de-datos)
4. [Componentes Principales](#-componentes-principales)
5. [Base de Datos](#-base-de-datos)
6. [APIs y Endpoints](#-apis-y-endpoints)
7. [Inteligencia Artificial](#-inteligencia-artificial)
8. [Integración con YouTube](#-integración-con-youtube)
9. [Sistema de Progreso](#-sistema-de-progreso)
10. [Frontend y UX](#-frontend-y-ux)

---

## 🎯 Visión General

El **Asistente Inteligente de Aprendizaje** es una aplicación web que utiliza **Inteligencia Artificial** para crear planes de estudio personalizados, generar contenido educativo y hacer seguimiento del progreso del usuario.

### ¿Qué hace el sistema?
1. **Crea planes de estudio** usando IA (OpenAI GPT-4)
2. **Busca videos educativos** en YouTube automáticamente
3. **Genera resúmenes** de contenido con IA
4. **Hace seguimiento** del progreso del usuario
5. **Crea quizzes** y flashcards para repaso

---

## 🏗️ Arquitectura del Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   Worker        │
│   (Next.js)     │◄──►│   (FastAPI)     │◄──►│   (Python)      │
│   Puerto 3000   │    │   Puerto 8000   │    │   Tareas IA     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   PostgreSQL    │    │     Redis       │    │   OpenAI API    │
│   Base de Datos │    │   Cache/Queue   │    │   YouTube API   │
│   Puerto 5432   │    │   Puerto 6379   │    │   Externas      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Componentes:

- **Frontend (Next.js)**: Interfaz de usuario, páginas web
- **Backend (FastAPI)**: API REST, lógica de negocio
- **Worker (Python)**: Tareas pesadas de IA en segundo plano
- **PostgreSQL**: Base de datos principal
- **Redis**: Cache y cola de tareas
- **OpenAI**: Generación de contenido con IA
- **YouTube**: Búsqueda de videos educativos

---

## 🔄 Flujo de Datos

### 1. Usuario Crea una Meta
```
Usuario → Frontend → Backend → Base de Datos
   ↓
"Quiero aprender React en 8 semanas"
```

### 2. Sistema Genera Plan con IA
```
Backend → Worker → OpenAI API
   ↓
Worker genera:
- 8 módulos temáticos
- 24 lecciones específicas
- 48 recursos (videos/artículos)
```

### 3. Búsqueda Automática de Videos
```
Worker → YouTube API
   ↓
Para cada lección busca:
- Videos relevantes
- Captions/subtítulos
- Metadatos
```

### 4. Generación de Resúmenes
```
Usuario → Frontend → Backend → Worker → OpenAI
   ↓
Genera:
- Resumen del contenido
- Puntos clave
- Glosario
- Ejemplos
- Flashcards
```

---

## 🧩 Componentes Principales

### Frontend (Next.js)

**Ubicación**: `apps/web/`

**Tecnologías**:
- Next.js 14 (App Router)
- React 18
- TypeScript
- Tailwind CSS
- Shadcn/ui

**Páginas principales**:
```
/login          - Autenticación
/dashboard      - Panel principal
/goals/new      - Crear metas
/plan/[goalId]  - Ver plan generado
/lesson/[id]    - Estudiar lección
/quiz/[id]      - Tomar quiz
/review         - Repaso con flashcards
/settings       - Configuración
```

**Características**:
- ✅ Responsive design
- ✅ Autenticación con JWT
- ✅ Estado global con React hooks
- ✅ Manejo de errores
- ✅ Loading states

### Backend (FastAPI)

**Ubicación**: `apps/api/`

**Tecnologías**:
- FastAPI
- SQLAlchemy (ORM)
- Alembic (migraciones)
- Pydantic (validación)
- JWT (autenticación)

**Estructura**:
```
app/
├── main.py              # Punto de entrada
├── core/
│   ├── config.py        # Configuración
│   ├── database.py      # Conexión DB
│   └── security.py      # JWT, passwords
├── models/              # Modelos de datos
├── schemas/             # Esquemas Pydantic
├── api/v1/endpoints/    # Endpoints REST
└── services/            # Lógica de negocio
```

**Endpoints principales**:
```
POST /auth/login         - Iniciar sesión
POST /auth/register      - Registrarse
GET  /goals              - Listar metas
POST /goals              - Crear meta
POST /planner/generate   - Generar plan IA
GET  /lessons/{id}       - Obtener lección
POST /progress           - Actualizar progreso
POST /resources/{id}/summarize - Generar resumen
```

### Worker (Python)

**Ubicación**: `apps/worker/`

**Propósito**: Ejecutar tareas pesadas de IA en segundo plano

**Tareas**:
1. **Generar planes de estudio**
   - Recibe: meta del usuario
   - Procesa: con OpenAI GPT-4
   - Genera: módulos, lecciones, recursos

2. **Buscar videos en YouTube**
   - Recibe: tema de lección
   - Busca: videos relevantes
   - Extrae: captions y metadatos

3. **Generar resúmenes**
   - Recibe: contenido de video/texto
   - Procesa: con OpenAI
   - Genera: resumen, puntos clave, flashcards

**Tecnologías**:
- Python 3.11
- RQ (Redis Queue)
- OpenAI API
- YouTube Data API v3
- httpx (HTTP client)

---

## 🗄️ Base de Datos

### Modelos Principales

**1. Usuario (`users`)**
```sql
id              SERIAL PRIMARY KEY
email           VARCHAR UNIQUE
password_hash   VARCHAR
name            VARCHAR
created_at      TIMESTAMP
```

**2. Meta (`goals`)**
```sql
id              SERIAL PRIMARY KEY
user_id         INTEGER REFERENCES users(id)
title           VARCHAR
description     TEXT
level           VARCHAR  -- beginner, intermediate, advanced
hours_per_week  INTEGER
weeks           INTEGER
status          VARCHAR  -- active, completed, paused
created_at      TIMESTAMP
```

**3. Módulo (`modules`)**
```sql
id              SERIAL PRIMARY KEY
goal_id         INTEGER REFERENCES goals(id)
title           VARCHAR
description     TEXT
week_number     INTEGER
order_index     INTEGER
```

**4. Lección (`lessons`)**
```sql
id              SERIAL PRIMARY KEY
module_id       INTEGER REFERENCES modules(id)
title           VARCHAR
description     TEXT
objectives      JSON
estimated_minutes INTEGER
order_index     INTEGER
```

**5. Recurso (`resources`)**
```sql
id              SERIAL PRIMARY KEY
lesson_id       INTEGER REFERENCES lessons(id)
title           VARCHAR
type            VARCHAR  -- video, article, exercise
source          VARCHAR  -- youtube, external
external_id     VARCHAR  -- YouTube video ID
url             VARCHAR
language        VARCHAR
extra_metadata  JSON     -- YouTube metadata
```

**6. Progreso (`progress`)**
```sql
id              SERIAL PRIMARY KEY
user_id         INTEGER REFERENCES users(id)
goal_id         INTEGER REFERENCES goals(id)
lesson_id       INTEGER REFERENCES lessons(id)
status          VARCHAR  -- not_started, in_progress, completed
percent_complete FLOAT
minutes_spent   INTEGER
started_at      TIMESTAMP
completed_at    TIMESTAMP
last_accessed   TIMESTAMP
```

**7. Resumen (`summaries`)**
```sql
id              SERIAL PRIMARY KEY
resource_id     INTEGER REFERENCES resources(id)
text            TEXT
key_points      JSON
glossary        JSON
examples        JSON
created_at      TIMESTAMP
```

**8. Flashcard (`flashcards`)**
```sql
id              SERIAL PRIMARY KEY
lesson_id       INTEGER REFERENCES lessons(id)
front           TEXT
back            TEXT
difficulty      INTEGER
last_reviewed   TIMESTAMP
next_review     TIMESTAMP
```

### Relaciones

```
Usuario (1) ──► (N) Metas
Meta (1) ──► (N) Módulos
Módulo (1) ──► (N) Lecciones
Lección (1) ──► (N) Recursos
Recurso (1) ──► (1) Resumen
Lección (1) ──► (N) Flashcards
Usuario (1) ──► (N) Progreso
```

---

## 🔌 APIs y Endpoints

### Autenticación

**POST /auth/login**
```json
Request:
{
  "email": "usuario@ejemplo.com",
  "password": "contraseña123"
}

Response:
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "usuario@ejemplo.com",
    "name": "Juan Pérez"
  }
}
```

### Metas y Planes

**POST /planner/generate**
```json
Request:
{
  "goal_id": 1,
  "regenerate": false
}

Response:
{
  "message": "Plan generation started",
  "task_id": "abc123-def456-ghi789"
}
```

**GET /goals/{goal_id}/plan**
```json
Response:
{
  "goal": {
    "id": 1,
    "title": "Aprender React",
    "total_weeks": 8,
    "total_hours": 80,
    "total_lessons": 24
  },
  "modules": [
    {
      "id": 1,
      "title": "Fundamentos de React",
      "week_number": 1,
      "lessons": [
        {
          "id": 1,
          "title": "Introducción a React",
          "objectives": ["Entender qué es React", "Crear primer componente"],
          "resources": [
            {
              "id": 1,
              "title": "¿Qué es React? - Introducción completa",
              "type": "video",
              "source": "youtube",
              "url": "https://youtube.com/watch?v=abc123"
            }
          ]
        }
      ]
    }
  ]
}
```

### Progreso

**POST /progress**
```json
Request:
{
  "lesson_id": 1,
  "status": "completed",
  "percent_complete": 1.0,
  "minutes_spent": 45
}

Response:
{
  "id": 1,
  "user_id": 1,
  "goal_id": 1,
  "lesson_id": 1,
  "status": "completed",
  "percent_complete": 1.0,
  "minutes_spent": 45,
  "completed_at": "2025-10-25T10:30:00Z"
}
```

### Resúmenes IA

**POST /resources/{resource_id}/summarize**
```json
Request: (vacío)

Response:
{
  "message": "Summary generated successfully",
  "summary": {
    "id": 1,
    "text": "React es una biblioteca de JavaScript para construir interfaces de usuario...",
    "key_points": [
      "React usa componentes reutilizables",
      "Virtual DOM mejora el rendimiento",
      "JSX permite escribir HTML en JavaScript"
    ],
    "glossary": {
      "Componente": "Bloque reutilizable de UI",
      "Props": "Datos que se pasan entre componentes",
      "State": "Datos internos del componente"
    },
    "examples": [
      "function MiComponente() { return <h1>Hola Mundo</h1>; }"
    ]
  }
}
```

---

## 🤖 Inteligencia Artificial

### OpenAI GPT-4 Integration

**Configuración**:
```python
# apps/api/app/services/openai_service.py
class OpenAIService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
    
    async def generate_completion(self, prompt: str, max_tokens: int = 2000):
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=0.7
        )
        return response.choices[0].message.content
```

### Generación de Planes

**Prompt para generar plan**:
```
Eres un experto en educación y creación de planes de estudio. 
Crea un plan detallado para aprender {tema} en {semanas} semanas, 
dedicando {horas_semana} horas por semana.

Nivel: {nivel}

Genera:
1. {semanas} módulos temáticos (uno por semana)
2. Cada módulo debe tener 2-4 lecciones específicas
3. Cada lección debe tener objetivos claros
4. Sugiere recursos (videos, artículos, ejercicios)

Formato JSON:
{
  "modules": [
    {
      "title": "Título del módulo",
      "description": "Descripción",
      "week_number": 1,
      "lessons": [
        {
          "title": "Título de lección",
          "description": "Descripción",
          "objectives": ["objetivo 1", "objetivo 2"],
          "estimated_minutes": 45,
          "resources": [
            {
              "title": "Recurso sugerido",
              "type": "video",
              "description": "Descripción del recurso"
            }
          ]
        }
      ]
    }
  ]
}
```

### Generación de Resúmenes

**Prompt para resumir**:
```
Analiza el siguiente contenido educativo y crea un resumen estructurado:

CONTENIDO:
{contenido}

NIVEL: {nivel}

Genera:
1. Resumen principal (máximo 500 palabras)
2. 5-7 puntos clave
3. Glosario con términos importantes
4. 2-3 ejemplos prácticos
5. 5 flashcards para repaso

Formato JSON:
{
  "summary": "Resumen principal...",
  "key_points": ["punto 1", "punto 2"],
  "glossary": {"término": "definición"},
  "examples": ["ejemplo 1", "ejemplo 2"],
  "flashcards": [
    {"front": "Pregunta", "back": "Respuesta"}
  ]
}
```

### Flujo de Generación

```
1. Usuario crea meta
   ↓
2. Frontend envía POST /planner/generate
   ↓
3. Backend crea tarea en Redis Queue
   ↓
4. Worker procesa tarea:
   a. Genera plan con OpenAI
   b. Busca videos en YouTube
   c. Guarda todo en base de datos
   ↓
5. Frontend consulta GET /goals/{id}/plan
   ↓
6. Muestra plan generado al usuario
```

---

## 📺 Integración con YouTube

### YouTube Data API v3

**Configuración**:
```python
# apps/api/app/services/youtube_service.py
class YouTubeService:
    def __init__(self):
        self.youtube = build('youtube', 'v3', developerKey=settings.YOUTUBE_API_KEY)
    
    async def search_videos(self, query: str, max_results: int = 5):
        request = self.youtube.search().list(
            part='snippet',
            q=query,
            type='video',
            maxResults=max_results,
            relevanceLanguage='es',
            videoCaption='closedCaption',
            order='relevance'
        )
        response = request.execute()
        return response['items']
```

### Búsqueda Automática

**Proceso**:
1. Worker recibe tema de lección
2. Construye query de búsqueda: `"{tema} tutorial español"`
3. Busca videos en YouTube
4. Filtra por:
   - Subtítulos disponibles
   - Idioma español
   - Relevancia
5. Extrae metadatos:
   - Título
   - Descripción
   - Duración
   - Thumbnail
   - Canal
6. Guarda en base de datos

**Ejemplo de búsqueda**:
```python
# Para lección "Introducción a React"
query = "React tutorial español principiantes"
videos = await youtube_service.search_videos(query, max_results=3)

# Resultado:
[
  {
    "id": "abc123def456",
    "title": "React desde cero - Tutorial completo",
    "description": "Aprende React paso a paso...",
    "duration": "PT45M30S",
    "channel": "Programación Fácil"
  }
]
```

### Extracción de Captions

**Proceso**:
1. Usuario solicita resumen de video
2. Sistema busca captions del video
3. Si existen, los extrae y procesa
4. Si no existen, usa placeholder content
5. Envía contenido a OpenAI para resumir

**Código**:
```python
async def get_captions(self, video_id: str, language: str = "es"):
    try:
        captions = self.youtube.captions().list(
            part='snippet',
            videoId=video_id
        ).execute()
        
        if not captions['items']:
            return None
            
        # Descargar captions
        caption_id = captions['items'][0]['id']
        caption_data = self.youtube.captions().download(
            id=caption_id
        ).execute()
        
        return {"text": caption_data}
    except Exception as e:
        logger.warning(f"Captions not available: {e}")
        return None
```

---

## 📊 Sistema de Progreso

### Seguimiento de Progreso

**Estados de lección**:
- `not_started`: No iniciada
- `in_progress`: En progreso
- `completed`: Completada

**Métricas**:
- Porcentaje de completado (0.0 - 1.0)
- Tiempo invertido (minutos)
- Timestamps (inicio, completado, último acceso)

### Cálculo de Progreso

**Por meta**:
```python
def calculate_goal_progress(goal_id: int, user_id: int):
    # Total de lecciones en la meta
    total_lessons = db.query(Lesson).join(Module).filter(
        Module.goal_id == goal_id
    ).count()
    
    # Lecciones completadas
    completed_lessons = db.query(Progress).join(Lesson).join(Module).filter(
        Module.goal_id == goal_id,
        Progress.user_id == user_id,
        Progress.status == "completed"
    ).count()
    
    # Progreso porcentual
    progress_percent = (completed_lessons / total_lessons) * 100
    
    return {
        "total_lessons": total_lessons,
        "completed_lessons": completed_lessons,
        "progress_percent": progress_percent
    }
```

**Por módulo**:
```python
def calculate_module_progress(module_id: int, user_id: int):
    lessons = db.query(Lesson).filter(Lesson.module_id == module_id).all()
    
    total_minutes = sum(lesson.estimated_minutes for lesson in lessons)
    completed_minutes = 0
    
    for lesson in lessons:
        progress = db.query(Progress).filter(
            Progress.lesson_id == lesson.id,
            Progress.user_id == user_id
        ).first()
        
        if progress and progress.status == "completed":
            completed_minutes += lesson.estimated_minutes
    
    return {
        "total_minutes": total_minutes,
        "completed_minutes": completed_minutes,
        "progress_percent": (completed_minutes / total_minutes) * 100
    }
```

### Dashboard Stats

**Métricas mostradas**:
- Metas activas
- Lecciones completadas hoy/semana/total
- Tiempo invertido
- Progreso por meta
- Próximas lecciones

**Código**:
```python
@router.get("/dashboard/stats")
async def get_dashboard_stats(current_user: User = Depends(get_current_user)):
    # Metas activas
    active_goals = db.query(Goal).filter(
        Goal.user_id == current_user.id,
        Goal.status == "active"
    ).count()
    
    # Lecciones completadas esta semana
    week_start = datetime.now() - timedelta(days=7)
    lessons_this_week = db.query(Progress).filter(
        Progress.user_id == current_user.id,
        Progress.status == "completed",
        Progress.completed_at >= week_start
    ).count()
    
    # Tiempo total invertido
    total_minutes = db.query(Progress).filter(
        Progress.user_id == current_user.id
    ).with_entities(func.sum(Progress.minutes_spent)).scalar() or 0
    
    return {
        "active_goals": active_goals,
        "lessons_completed_week": lessons_this_week,
        "total_minutes_studied": total_minutes,
        "total_hours_studied": round(total_minutes / 60, 1)
    }
```

---

## 🎨 Frontend y UX

### Arquitectura Frontend

**Next.js App Router**:
```
src/app/
├── layout.tsx          # Layout principal
├── page.tsx            # Página de inicio
├── login/page.tsx      # Autenticación
├── register/page.tsx   # Registro
├── dashboard/page.tsx  # Panel principal
├── goals/
│   └── new/page.tsx    # Crear meta
├── plan/
│   └── [goalId]/page.tsx # Ver plan
├── lesson/
│   └── [id]/page.tsx  # Estudiar lección
├── quiz/
│   └── [id]/page.tsx  # Tomar quiz
├── review/page.tsx     # Repaso flashcards
└── settings/page.tsx  # Configuración
```

### Estado y Autenticación

**Autenticación JWT**:
```typescript
// src/lib/auth.ts
export const auth = {
  login: async (email: string, password: string) => {
    const response = await api.post('/auth/login', { email, password })
    const { access_token, user } = response.data
    
    localStorage.setItem('access_token', access_token)
    localStorage.setItem('user', JSON.stringify(user))
    
    return user
  },
  
  logout: () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user')
    window.location.href = '/login'
  },
  
  getCurrentUser: () => {
    const user = localStorage.getItem('user')
    return user ? JSON.parse(user) : null
  }
}
```

**API Client**:
```typescript
// src/lib/api.ts
const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  timeout: 10000
})

// Interceptor para agregar token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Interceptor para manejar errores
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      auth.logout()
    }
    return Promise.reject(error)
  }
)
```

### Componentes Reutilizables

**Button Component**:
```typescript
// src/components/ui/button.tsx
interface ButtonProps {
  variant?: 'default' | 'outline' | 'ghost'
  size?: 'sm' | 'md' | 'lg'
  children: React.ReactNode
  onClick?: () => void
  disabled?: boolean
}

export const Button: React.FC<ButtonProps> = ({
  variant = 'default',
  size = 'md',
  children,
  onClick,
  disabled = false
}) => {
  return (
    <button
      className={cn(
        'inline-flex items-center justify-center rounded-md font-medium transition-colors',
        variants[variant],
        sizes[size],
        disabled && 'opacity-50 cursor-not-allowed'
      )}
      onClick={onClick}
      disabled={disabled}
    >
      {children}
    </button>
  )
}
```

**Loading States**:
```typescript
// src/components/ui/loading.tsx
export const LoadingSpinner = () => (
  <div className="flex items-center justify-center p-8">
    <Loader2 className="h-8 w-8 animate-spin text-primary" />
    <span className="ml-2">Cargando...</span>
  </div>
)

export const LoadingCard = () => (
  <div className="rounded-lg border p-6">
    <div className="animate-pulse">
      <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
      <div className="h-4 bg-gray-200 rounded w-1/2"></div>
    </div>
  </div>
)
```

### Responsive Design

**Tailwind CSS**:
```typescript
// Mobile-first approach
<div className="
  grid 
  grid-cols-1 
  md:grid-cols-2 
  lg:grid-cols-3 
  gap-4
  p-4
  md:p-6
  lg:p-8
">
  {/* Cards responsivas */}
</div>

// Breakpoints:
// sm: 640px
// md: 768px  
// lg: 1024px
// xl: 1280px
```

### Manejo de Errores

**Error Boundary**:
```typescript
// src/components/error-boundary.tsx
export class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props)
    this.state = { hasError: false, error: null }
  }
  
  static getDerivedStateFromError(error) {
    return { hasError: true, error }
  }
  
  componentDidCatch(error, errorInfo) {
    console.error('Error caught by boundary:', error, errorInfo)
  }
  
  render() {
    if (this.state.hasError) {
      return (
        <div className="flex flex-col items-center justify-center p-8">
          <h2 className="text-xl font-semibold mb-4">Algo salió mal</h2>
          <Button onClick={() => window.location.reload()}>
            Recargar página
          </Button>
        </div>
      )
    }
    
    return this.props.children
  }
}
```

**Error Handling en APIs**:
```typescript
// src/hooks/useApi.ts
export const useApi = () => {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  
  const callApi = async (apiCall: () => Promise<any>) => {
    try {
      setLoading(true)
      setError(null)
      const result = await apiCall()
      return result
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || err.message || 'Error desconocido'
      setError(errorMessage)
      throw err
    } finally {
      setLoading(false)
    }
  }
  
  return { callApi, loading, error }
}
```

---

## 🔧 Configuración y Deployment

### Variables de Entorno

**Backend (.env)**:
```bash
# Base de datos
DATABASE_URL=postgresql://user:password@localhost:5432/learning_assistant

# Redis
REDIS_URL=redis://localhost:6379

# APIs externas
OPENAI_API_KEY=sk-...
YOUTUBE_API_KEY=AIzaSy...

# JWT
SECRET_KEY=tu-clave-secreta-super-segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Configuración
ENVIRONMENT=development
DEBUG=true
```

**Frontend (.env.local)**:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Docker Compose

**Servicios**:
```yaml
# docker-compose.yml
services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: learning_assistant
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  api:
    build:
      context: .
      dockerfile: ./apps/api/Dockerfile
    environment:
      DATABASE_URL: postgresql://user:password@postgres:5432/learning_assistant
      REDIS_URL: redis://redis:6379
    depends_on:
      - postgres
      - redis
    ports:
      - "8000:8000"

  worker:
    build:
      context: .
      dockerfile: ./apps/worker/Dockerfile
    environment:
      DATABASE_URL: postgresql://user:password@postgres:5432/learning_assistant
      REDIS_URL: redis://redis:6379
    depends_on:
      - postgres
      - redis

  web:
    build:
      context: .
      dockerfile: ./apps/web/Dockerfile
    environment:
      NEXT_PUBLIC_API_URL: http://localhost:8000
    ports:
      - "3000:3000"
```

### Migraciones de Base de Datos

**Alembic**:
```bash
# Crear migración
alembic revision --autogenerate -m "Add new table"

# Aplicar migraciones
alembic upgrade head

# Revertir migración
alembic downgrade -1
```

**Ejemplo de migración**:
```python
# alembic/versions/xxx_add_progress_table.py
def upgrade():
    op.create_table('progress',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('lesson_id', sa.Integer(), nullable=False),
        sa.Column('status', sa.String(), nullable=False),
        sa.Column('percent_complete', sa.Float(), nullable=False),
        sa.Column('minutes_spent', sa.Integer(), nullable=False),
        sa.Column('started_at', sa.DateTime(), nullable=True),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.Column('last_accessed', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_foreign_key('fk_progress_user', 'progress', 'users', ['user_id'], ['id'])
    op.create_foreign_key('fk_progress_lesson', 'progress', 'lessons', ['lesson_id'], ['id'])

def downgrade():
    op.drop_table('progress')
```

---

## 🚀 Flujo Completo de Usuario

### 1. Registro y Login
```
Usuario → /register → Completa formulario → Backend crea usuario → JWT token → Dashboard
```

### 2. Crear Meta de Aprendizaje
```
Dashboard → "Nueva Meta" → Formulario:
- Título: "Aprender React"
- Nivel: "Principiante" 
- Horas/semana: 10
- Plazo: 8 semanas
→ Click "Crear meta y generar plan"
```

### 3. Generación de Plan con IA
```
Frontend → POST /planner/generate → Backend → Worker → OpenAI GPT-4
↓
Worker genera:
- 8 módulos (uno por semana)
- 24 lecciones (3 por módulo)
- 48 recursos (2 por lección)
↓
Worker → YouTube API → Busca videos relevantes
↓
Todo guardado en PostgreSQL
↓
Frontend → GET /goals/{id}/plan → Muestra plan generado
```

### 4. Estudiar Lección
```
Plan → Click lección → /lesson/{id} → Muestra:
- Objetivos de la lección
- Recursos (videos/artículos)
- Botón "Generar resumen con IA"
- Botón "Marcar como completada"
```

### 5. Generar Resumen IA
```
Click "Generar resumen" → POST /resources/{id}/summarize → Worker:
↓
Worker → YouTube API → Extrae captions del video
↓
Worker → OpenAI → Genera:
- Resumen del contenido
- Puntos clave
- Glosario
- Ejemplos
- Flashcards
↓
Todo guardado en base de datos
↓
Frontend muestra resumen generado
```

### 6. Marcar como Completada
```
Click "Marcar como completada" → POST /progress:
{
  "lesson_id": 1,
  "status": "completed",
  "percent_complete": 1.0,
  "minutes_spent": 45
}
↓
Backend actualiza progreso
↓
Frontend muestra confirmación
↓
Redirige a dashboard con progreso actualizado
```

### 7. Exportar Plan
```
Plan → Click "Exportar PDF" → window.print() → Diálogo impresión:
- Seleccionar "Guardar como PDF"
- Elegir ubicación
- Guardar
→ PDF con plan completo generado
```

---

## 🎯 Características Técnicas Avanzadas

### Cache y Performance

**Redis Cache**:
```python
# Cache de planes generados
@cache.memoize(timeout=3600)  # 1 hora
def get_plan_cached(goal_id: int):
    return generate_plan_from_db(goal_id)

# Cache de resúmenes
@cache.memoize(timeout=86400)  # 24 horas
def get_summary_cached(resource_id: int):
    return get_summary_from_db(resource_id)
```

**Optimizaciones Frontend**:
```typescript
// Lazy loading de componentes
const LessonPage = lazy(() => import('./lesson/[id]/page'))

// Memoización de componentes pesados
const ExpensiveComponent = memo(({ data }) => {
  return <div>{/* Componente pesado */}</div>
})

// Debounce en búsquedas
const debouncedSearch = useMemo(
  () => debounce((query: string) => {
    searchLessons(query)
  }, 300),
  []
)
```

### Seguridad

**JWT Tokens**:
```python
# Generación de token
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# Validación de token
def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

**Validación de Datos**:
```python
# Pydantic schemas
class GoalCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    level: str = Field(..., regex="^(beginner|intermediate|advanced)$")
    hours_per_week: int = Field(..., ge=1, le=40)
    weeks: int = Field(..., ge=1, le=52)
    
    @validator('title')
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()
```

### Monitoreo y Logs

**Logging Estructurado**:
```python
# apps/api/app/core/logging.py
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno
        }
        
        if hasattr(record, 'user_id'):
            log_entry['user_id'] = record.user_id
            
        if hasattr(record, 'request_id'):
            log_entry['request_id'] = record.request_id
            
        return json.dumps(log_entry)

# Configuración
logger = logging.getLogger(__name__)
handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger.addHandler(handler)
logger.setLevel(logging.INFO)
```

**Health Checks**:
```python
# apps/api/app/main.py
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0",
        "services": {
            "database": check_database_connection(),
            "redis": check_redis_connection(),
            "openai": check_openai_connection()
        }
    }
```

---

## 📈 Escalabilidad y Optimizaciones

### Base de Datos

**Índices Optimizados**:
```sql
-- Índices para consultas frecuentes
CREATE INDEX idx_goals_user_id ON goals(user_id);
CREATE INDEX idx_lessons_module_id ON lessons(module_id);
CREATE INDEX idx_progress_user_lesson ON progress(user_id, lesson_id);
CREATE INDEX idx_progress_status ON progress(status);
CREATE INDEX idx_resources_lesson_id ON resources(lesson_id);

-- Índice compuesto para dashboard
CREATE INDEX idx_progress_user_status_completed ON progress(user_id, status, completed_at) 
WHERE status = 'completed';
```

**Consultas Optimizadas**:
```python
# Usar select_related para evitar N+1 queries
lessons = db.query(Lesson).options(
    selectinload(Lesson.resources),
    selectinload(Lesson.module).selectinload(Module.goal)
).filter(Module.goal_id == goal_id).all()

# Paginación para listas grandes
def get_lessons_paginated(page: int = 1, size: int = 20):
    offset = (page - 1) * size
    lessons = db.query(Lesson).offset(offset).limit(size).all()
    total = db.query(Lesson).count()
    
    return {
        "lessons": lessons,
        "total": total,
        "page": page,
        "size": size,
        "pages": (total + size - 1) // size
    }
```

### Worker y Queue

**Procesamiento Asíncrono**:
```python
# apps/worker/tasks.py
from rq import Queue
from redis import Redis

redis_conn = Redis.from_url(settings.REDIS_URL)
queue = Queue('default', connection=redis_conn)

@queue.job(timeout=300)  # 5 minutos timeout
def generate_plan_task(goal_id: int):
    """Tarea para generar plan con IA"""
    try:
        # Generar plan
        plan_data = generate_plan_with_ai(goal_id)
        
        # Buscar videos
        search_youtube_videos(plan_data)
        
        # Guardar en base de datos
        save_plan_to_database(goal_id, plan_data)
        
        return {"status": "success", "goal_id": goal_id}
    except Exception as e:
        logger.error(f"Error generating plan for goal {goal_id}: {e}")
        raise

@queue.job(timeout=60)  # 1 minuto timeout
def generate_summary_task(resource_id: int):
    """Tarea para generar resumen con IA"""
    try:
        summary_data = generate_summary_with_ai(resource_id)
        save_summary_to_database(resource_id, summary_data)
        return {"status": "success", "resource_id": resource_id}
    except Exception as e:
        logger.error(f"Error generating summary for resource {resource_id}: {e}")
        raise
```

**Manejo de Errores en Queue**:
```python
# Reintentos automáticos
@queue.job(retry=3, retry_delay=60)
def retryable_task(data):
    # Tarea que puede fallar
    pass

# Dead letter queue para tareas fallidas
@queue.job(on_failure=handle_failure)
def task_with_failure_handling(data):
    pass

def handle_failure(job, exc_type, exc_value, traceback):
    logger.error(f"Task {job.id} failed: {exc_value}")
    # Enviar notificación o guardar en dead letter queue
```

### Frontend Performance

**Code Splitting**:
```typescript
// Lazy loading de rutas
const Dashboard = lazy(() => import('./dashboard/page'))
const LessonPage = lazy(() => import('./lesson/[id]/page'))
const QuizPage = lazy(() => import('./quiz/[id]/page'))

// Suspense boundaries
<Suspense fallback={<LoadingSpinner />}>
  <Dashboard />
</Suspense>
```

**Optimización de Bundle**:
```typescript
// next.config.js
module.exports = {
  experimental: {
    optimizeCss: true,
    optimizePackageImports: ['@radix-ui/react-icons']
  },
  webpack: (config) => {
    config.optimization.splitChunks = {
      chunks: 'all',
      cacheGroups: {
        vendor: {
          test: /[\\/]node_modules[\\/]/,
          name: 'vendors',
          chunks: 'all',
        },
      },
    }
    return config
  }
}
```

---

## 🔍 Debugging y Troubleshooting

### Logs del Sistema

**Backend Logs**:
```bash
# Ver logs de API
docker logs learning_assistant_api -f

# Ver logs de Worker
docker logs learning_assistant_worker -f

# Ver logs de base de datos
docker logs learning_assistant_db -f
```

**Frontend Logs**:
```bash
# Ver logs de Next.js
docker logs learning_assistant_web -f

# En desarrollo
npm run dev
# Logs aparecen en consola del navegador
```

### Debugging Común

**1. Error de Conexión a Base de Datos**:
```bash
# Verificar que PostgreSQL esté corriendo
docker ps | grep postgres

# Verificar conexión
docker exec -it learning_assistant_api python -c "
from app.core.database import engine
print(engine.execute('SELECT 1').scalar())
"
```

**2. Error de OpenAI API**:
```bash
# Verificar API key
docker exec -it learning_assistant_api python -c "
from app.core.config import settings
print('OpenAI API Key:', settings.OPENAI_API_KEY[:10] + '...')
"

# Probar conexión
curl -H "Authorization: Bearer $OPENAI_API_KEY" \
  https://api.openai.com/v1/models
```

**3. Error de YouTube API**:
```bash
# Verificar API key
docker exec -it learning_assistant_api python -c "
from app.core.config import settings
print('YouTube API Key:', settings.YOUTUBE_API_KEY[:10] + '...')
"

# Probar API
curl "https://www.googleapis.com/youtube/v3/search?part=snippet&q=test&key=$YOUTUBE_API_KEY"
```

**4. Error de Frontend**:
```bash
# Verificar compilación
docker exec -it learning_assistant_web npm run build

# Verificar variables de entorno
docker exec -it learning_assistant_web printenv | grep NEXT_PUBLIC
```

### Monitoreo de Performance

**Métricas de Base de Datos**:
```sql
-- Consultas lentas
SELECT query, mean_time, calls 
FROM pg_stat_statements 
ORDER BY mean_time DESC 
LIMIT 10;

-- Tamaño de tablas
SELECT schemaname, tablename, 
       pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables 
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

**Métricas de Redis**:
```bash
# Conectar a Redis
docker exec -it learning_assistant_redis redis-cli

# Ver estadísticas
INFO memory
INFO stats

# Ver cola de tareas
LLEN rq:queue:default
```

---

## 🎓 Conclusión

El **Asistente Inteligente de Aprendizaje** es un sistema complejo pero bien estructurado que combina:

### Tecnologías Modernas
- **Frontend**: Next.js 14, React 18, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL, Redis
- **IA**: OpenAI GPT-4, YouTube Data API v3
- **Deployment**: Docker, Docker Compose

### Arquitectura Escalable
- **Microservicios**: API, Worker, Frontend separados
- **Base de datos relacional**: PostgreSQL con migraciones
- **Cache y Queue**: Redis para performance
- **Procesamiento asíncrono**: Worker para tareas pesadas

### Funcionalidades Avanzadas
- **Generación de planes con IA**: Personalizados y estructurados
- **Búsqueda automática de contenido**: YouTube integration
- **Resúmenes inteligentes**: Con puntos clave y flashcards
- **Seguimiento de progreso**: Métricas detalladas
- **UX moderna**: Responsive, intuitiva, rápida

### Flujo de Datos Completo
```
Usuario → Frontend → API → Worker → IA → Base de Datos → Cache → Usuario
```

El sistema está diseñado para ser **escalable**, **mantenible** y **extensible**, permitiendo agregar nuevas funcionalidades como:
- Más fuentes de contenido (Coursera, Khan Academy)
- Diferentes modelos de IA (Claude, Gemini)
- Análisis avanzado de progreso
- Gamificación
- Colaboración entre usuarios

**El código está bien documentado, testeado y listo para producción.** 🚀
