"""OpenAI Service"""

from openai import OpenAI
from typing import Dict, Any, Optional, List
import json

from app.core.config import settings
from app.core.logging import logger
from app.core.redis import redis_client


class OpenAIService:
    """Service for OpenAI API interactions"""
    
    def __init__(self):
        self._client = None
        self.model = settings.OPENAI_MODEL
        self.fallback_model = settings.OPENAI_FALLBACK_MODEL
    
    @property
    def client(self):
        """Lazy initialization of OpenAI client"""
        if self._client is None:
            api_key = settings.OPENAI_API_KEY
            if not api_key or api_key == "":
                logger.warning("OPENAI_API_KEY not configured. OpenAI features will be disabled.")
                return None
            try:
                self._client = OpenAI(api_key=api_key)
            except Exception as e:
                logger.error(f"Failed to initialize OpenAI client: {e}")
                return None
        return self._client
    
    async def generate_completion(
        self,
        prompt: str,
        system_message: Optional[str] = None,
        temperature: float = None,
        max_tokens: int = None,
        response_format: Optional[Dict[str, str]] = None,
    ) -> str:
        """Generate a completion using OpenAI"""
        if not self.client:
            raise ValueError("OpenAI client not configured. Please set OPENAI_API_KEY.")
        
        try:
            messages = []
            
            if system_message:
                messages.append({"role": "system", "content": system_message})
            
            messages.append({"role": "user", "content": prompt})
            
            kwargs = {
                "model": self.model,
                "messages": messages,
                "temperature": temperature or settings.OPENAI_TEMPERATURE,
                "max_tokens": max_tokens or settings.OPENAI_MAX_TOKENS,
            }
            
            if response_format:
                kwargs["response_format"] = response_format
            
            response = self.client.chat.completions.create(**kwargs)
            
            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"OpenAI completion error: {e}")
            raise
    
    async def generate_json_completion(
        self,
        prompt: str,
        system_message: Optional[str] = None,
        temperature: float = None,
    ) -> Dict[str, Any]:
        """Generate a JSON completion"""
        try:
            response_text = await self.generate_completion(
                prompt=prompt,
                system_message=system_message,
                temperature=temperature,
                response_format={"type": "json_object"},
            )
            
            return json.loads(response_text)
        
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {e}")
            logger.error(f"Response text: {response_text}")
            raise
    
    async def generate_plan(
        self,
        goal_title: str,
        goal_description: str,
        level: str,
        weekly_hours: int,
        deadline_weeks: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Generate a learning plan"""
        
        # Check cache
        cache_key = f"plan:{goal_title}:{level}:{weekly_hours}"
        cached = redis_client.get(cache_key)
        if cached:
            logger.info("Returning cached plan")
            return cached
        
        system_prompt = """Eres un planificador curricular experto. Dado el objetivo, nivel y tiempo disponible, 
produce un plan por semanas con módulos, lecciones, resultados, estimaciones de tiempo y recursos 
(prioriza videos con captions, artículos de calidad y prácticas). 

Devuelve JSON válido siguiendo este esquema:
{
    "total_weeks": number,
    "total_hours": number,
    "modules": [
        {
            "title": string,
            "description": string,
            "week_number": number,
            "outcomes": [string],
            "lessons": [
                {
                    "title": string,
                    "description": string,
                    "outcomes": [string],
                    "estimated_minutes": number,
                    "resources": [
                        {
                            "type": "video|article|document",
                            "source": "youtube|web",
                            "title": string,
                            "url": string,
                            "rationale": string
                        }
                    ]
                }
            ]
        }
    ]
}"""
        
        user_prompt = f"""Genera un plan de estudio para:

Objetivo: {goal_title}
Descripción: {goal_description}
Nivel: {level}
Horas por semana: {weekly_hours}
{f"Plazo: {deadline_weeks} semanas" if deadline_weeks else ""}

Requisitos:
- Divide el contenido en módulos semanales
- Cada módulo debe tener 3-5 lecciones
- Incluye resultados de aprendizaje medibles
- Sugiere recursos específicos (videos de YouTube, artículos, documentos)
- Estima tiempos realistas
- Construye conocimiento de forma progresiva"""
        
        try:
            result = await self.generate_json_completion(
                prompt=user_prompt,
                system_message=system_prompt,
                temperature=0.7,
            )
            
            # Cache for 1 hour
            redis_client.set(cache_key, result, ttl=3600)
            
            return result
        
        except Exception as e:
            logger.error(f"Failed to generate plan: {e}")
            raise
    
    async def generate_summary(
        self,
        content: str,
        level: str = "intermediate",
        max_length: int = 600,
    ) -> Dict[str, Any]:
        """Generate an interactive summary"""
        
        system_prompt = f"""Eres un explicador pedagógico. Resume el texto en {max_length} palabras aproximadamente, 
incluye: 5-8 puntos clave, un glosario (10 términos), 3 ejemplos prácticos y genera 8-12 tarjetas SRS (front/back). 
Adapta la explicación al nivel {level.upper()}.

Devuelve JSON con:
{{
    "summary": string,
    "key_points": [string],
    "glossary": {{"term": "definition"}},
    "examples": [string],
    "flashcards": [{{"front": string, "back": string}}]
}}"""
        
        user_prompt = f"Resume el siguiente contenido:\n\n{content[:4000]}"
        
        try:
            result = await self.generate_json_completion(
                prompt=user_prompt,
                system_message=system_prompt,
                temperature=0.5,
            )
            
            return result
        
        except Exception as e:
            logger.error(f"Failed to generate summary: {e}")
            raise
    
    async def generate_quiz(
        self,
        topic: str,
        num_questions: int = 10,
        difficulty_distribution: Optional[Dict[str, int]] = None,
    ) -> Dict[str, Any]:
        """Generate a quiz"""
        
        if not difficulty_distribution:
            difficulty_distribution = {
                "easy": 30,
                "medium": 50,
                "hard": 20,
            }
        
        system_prompt = """Genera un quiz con distribución de dificultad especificada. 
Cada pregunta incluye: enunciado claro, 3-5 opciones, respuesta correcta, explicación, 
etiqueta Bloom, tiempo sugerido.

Devuelve JSON:
{
    "questions": [
        {
            "type": "multiple_choice|true_false",
            "prompt": string,
            "options": [string],
            "correct": string,
            "explanation": string,
            "bloom": "remember|understand|apply|analyze|evaluate|create",
            "difficulty": "easy|medium|hard",
            "suggested_seconds": number
        }
    ]
}"""
        
        user_prompt = f"""Genera un quiz de {num_questions} preguntas sobre: {topic}

Distribución de dificultad: {json.dumps(difficulty_distribution)}

Requisitos:
- Varía el tipo de preguntas
- Incluye explicaciones detalladas
- Asigna nivel de Bloom apropiado
- Tiempo sugerido por pregunta"""
        
        try:
            result = await self.generate_json_completion(
                prompt=user_prompt,
                system_message=system_prompt,
                temperature=0.7,
            )
            
            return result
        
        except Exception as e:
            logger.error(f"Failed to generate quiz: {e}")
            raise


# Global instance
openai_service = OpenAIService()

