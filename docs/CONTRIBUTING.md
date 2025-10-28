# Guía de Contribución

¡Gracias por tu interés en contribuir al Asistente Inteligente de Aprendizaje! 🎓

## Código de Conducta

Este proyecto se adhiere a un código de conducta. Al participar, se espera que mantengas este código. Por favor reporta comportamientos inaceptables a conduct@example.com.

## ¿Cómo puedo contribuir?

### Reportar Bugs

Los bugs se rastrean como GitHub Issues. Antes de crear un issue:

1. **Revisa si ya existe** un issue similar
2. **Usa una plantilla** de issue si está disponible
3. **Incluye información detallada**:
   - Pasos para reproducir
   - Comportamiento esperado vs. actual
   - Screenshots si aplica
   - Versión del software
   - Sistema operativo

### Sugerir Mejoras

Las sugerencias de mejoras también se rastrean como GitHub Issues:

1. **Título claro y descriptivo**
2. **Descripción detallada** de la funcionalidad sugerida
3. **Explicación** de por qué sería útil
4. **Mockups/wireframes** si aplica

### Pull Requests

1. **Fork el repositorio**
2. **Crea una rama** desde `develop`:
   ```bash
   git checkout -b feature/mi-nueva-feature
   ```

3. **Commits convencionales**:
   ```
   feat: agregar sistema de notificaciones
   fix: corregir bug en generación de quizzes
   docs: actualizar README con instrucciones
   style: formatear código con black
   refactor: reorganizar estructura de carpetas
   test: agregar tests para SRS service
   chore: actualizar dependencias
   ```

4. **Escribe tests** para tu código
5. **Asegúrate que los tests pasen**:
   ```bash
   make test
   ```

6. **Ejecuta el linter**:
   ```bash
   make lint
   ```

7. **Push a tu fork**:
   ```bash
   git push origin feature/mi-nueva-feature
   ```

8. **Abre un Pull Request** contra `develop`

### Guía de Estilo

#### Python (Backend)
- **PEP 8** como base
- **Black** para formateo automático
- **Ruff** para linting
- **Type hints** en funciones públicas
- **Docstrings** en clases y funciones complejas

```python
def generate_plan(
    goal_title: str,
    level: str,
    weekly_hours: int,
) -> Dict[str, Any]:
    """
    Genera un plan de estudio personalizado.
    
    Args:
        goal_title: Título de la meta de aprendizaje
        level: Nivel del estudiante (beginner/intermediate/advanced)
        weekly_hours: Horas disponibles por semana
    
    Returns:
        Plan de estudio en formato JSON
    """
    # Implementación
    pass
```

#### TypeScript (Frontend)
- **ESLint** + **Prettier**
- **Functional components** con hooks
- **Named exports** preferidos sobre default
- **Type annotations** explícitas

```typescript
interface GoalFormData {
  title: string
  description?: string
  level: 'beginner' | 'intermediate' | 'advanced'
  weeklyHours: number
}

export function GoalForm({ onSubmit }: GoalFormProps) {
  // Implementación
}
```

### Estructura de Commits

**Formato**:
```
<type>(<scope>): <subject>

<body>

<footer>
```

**Ejemplo**:
```
feat(api): agregar endpoint para exportar progreso

Permite a los usuarios exportar su progreso en formato JSON o CSV.
Incluye filtrado por fechas y goals específicos.

Closes #123
```

### Proceso de Review

1. Al menos **1 aprobación** requerida
2. **CI debe pasar** (tests + linting)
3. **Sin conflictos** con la rama base
4. **Código revisado** por mantenedores

### Configuración del Entorno de Desarrollo

1. **Instalar dependencias**:
   ```bash
   # Backend
   cd apps/api
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

   # Frontend
   cd apps/web
   npm install
   ```

2. **Configurar variables de entorno**:
   ```bash
   cp .env.sample .env
   # Editar .env con tus claves
   ```

3. **Levantar servicios**:
   ```bash
   docker-compose up -d postgres redis
   ```

4. **Ejecutar migraciones**:
   ```bash
   cd apps/api
   alembic upgrade head
   ```

5. **Cargar datos de ejemplo**:
   ```bash
   python scripts/seed.py
   ```

6. **Iniciar en desarrollo**:
   ```bash
   # Backend
   cd apps/api
   uvicorn app.main:app --reload

   # Frontend (otra terminal)
   cd apps/web
   npm run dev
   ```

### Ejecutar Tests

```bash
# Backend
cd apps/api
pytest

# Frontend
cd apps/web
npm test

# E2E
cd apps/web
npm run test:e2e
```

### Prioridades de Desarrollo

**High Priority**:
- Bugs críticos
- Seguridad
- Performance
- Accesibilidad

**Medium Priority**:
- Nuevas features planificadas
- Mejoras UX
- Documentación

**Low Priority**:
- Refactorings no urgentes
- Optimizaciones menores
- Nice-to-haves

### Comunicación

- **GitHub Issues**: Para bugs y features
- **GitHub Discussions**: Para preguntas y discusiones
- **Pull Requests**: Para cambios de código
- **Discord/Slack**: [Link si existe] Para chat en tiempo real

### Reconocimientos

Los contribuidores serán agregados a:
- `CONTRIBUTORS.md`
- Sección de créditos en el README
- Release notes cuando aplique

### Licencia

Al contribuir, aceptas que tus contribuciones serán licenciadas bajo la misma licencia del proyecto (MIT).

### Preguntas

¿Tienes preguntas? Abre un GitHub Discussion o contacta a maintainers@example.com

---

¡Gracias por contribuir! 🚀

