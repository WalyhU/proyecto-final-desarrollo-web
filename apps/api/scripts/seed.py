"""
Seed database with example data
"""

import sys
import os
from datetime import date, datetime, timedelta

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.core.security import get_password_hash
from app.models.user import User
from app.models.goal import Goal, Skill, LevelEnum
from app.models.curriculum import Module, Lesson
from app.models.resource import Resource
from app.models.quiz import Quiz, Question
from app.models.flashcard import Flashcard
from app.core.logging import logger


def seed_database():
    """Seed the database with example data"""
    
    logger.info("Starting database seeding...")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if demo user already exists
        existing_user = db.query(User).filter(User.email == "demo@example.com").first()
        if existing_user:
            logger.info("Demo data already exists. Skipping seed.")
            return
        
        # Create demo user
        demo_user = User(
            email="demo@example.com",
            password_hash=get_password_hash("Demo123!"),
            name="Demo User",
            locale="es",
            is_active=True,
            is_verified=True,
        )
        db.add(demo_user)
        db.flush()
        
        logger.info(f"Created demo user: {demo_user.email}")
        
        # Create goal: "Python para análisis de datos en 12 semanas"
        goal = Goal(
            user_id=demo_user.id,
            title="Python para análisis de datos en 12 semanas",
            description="Aprender Python desde cero hasta poder realizar análisis de datos profesionales usando pandas, numpy y visualizaciones.",
            domain="Data Science",
            level=LevelEnum.BEGINNER,
            deadline=date.today() + timedelta(weeks=12),
            weekly_hours=10,
            status="active",
        )
        db.add(goal)
        db.flush()
        
        logger.info(f"Created goal: {goal.title}")
        
        # Create skills
        skills_data = [
            {"name": "Fundamentos de Python", "description": "Sintaxis básica, variables, tipos de datos, estructuras de control"},
            {"name": "Estructuras de datos", "description": "Listas, tuplas, diccionarios, sets"},
            {"name": "Funciones y módulos", "description": "Definición de funciones, parámetros, módulos y paquetes"},
            {"name": "Programación orientada a objetos", "description": "Clases, objetos, herencia, polimorfismo"},
            {"name": "Manejo de datos con Pandas", "description": "DataFrames, Series, limpieza y transformación de datos"},
            {"name": "Análisis numérico con NumPy", "description": "Arrays, operaciones matemáticas, álgebra lineal"},
            {"name": "Visualización de datos", "description": "Matplotlib, Seaborn, gráficos estadísticos"},
        ]
        
        for idx, skill_data in enumerate(skills_data):
            skill = Skill(
                goal_id=goal.id,
                name=skill_data["name"],
                description=skill_data["description"],
                order=idx,
            )
            db.add(skill)
        
        logger.info(f"Created {len(skills_data)} skills")
        
        # Module 1: Introducción a Python
        module1 = Module(
            goal_id=goal.id,
            title="Introducción a Python",
            description="Fundamentos del lenguaje Python",
            outcomes=[
                "Comprender la sintaxis básica de Python",
                "Trabajar con variables y tipos de datos",
                "Usar estructuras de control (if, for, while)",
            ],
            week_number=1,
            order=0,
        )
        db.add(module1)
        db.flush()
        
        # Lesson 1.1
        lesson1_1 = Lesson(
            module_id=module1.id,
            title="Configuración del entorno Python",
            description="Instalación y configuración de Python y herramientas esenciales",
            outcomes=[
                "Instalar Python en tu sistema",
                "Configurar un entorno virtual",
                "Usar Jupyter Notebook",
            ],
            estimated_minutes=45,
            order=0,
        )
        db.add(lesson1_1)
        db.flush()
        
        # Resources for lesson 1.1
        resource1_1_1 = Resource(
            lesson_id=lesson1_1.id,
            type="video",
            source="youtube",
            title="Python Tutorial for Beginners - Install and Setup",
            url="https://www.youtube.com/watch?v=YYXdXT2l-Gg",
            external_id="YYXdXT2l-Gg",
            language="en",
            duration_minutes=15,
            captions_available=True,
            order=0,
        )
        db.add(resource1_1_1)
        
        resource1_1_2 = Resource(
            lesson_id=lesson1_1.id,
            type="article",
            source="web",
            title="Guía de instalación de Python (Documentación oficial)",
            url="https://docs.python.org/es/3/using/index.html",
            language="es",
            order=1,
        )
        db.add(resource1_1_2)
        
        # Lesson 1.2
        lesson1_2 = Lesson(
            module_id=module1.id,
            title="Variables y tipos de datos",
            description="Trabajar con diferentes tipos de datos en Python",
            outcomes=[
                "Declarar y usar variables",
                "Entender tipos de datos: int, float, str, bool",
                "Realizar conversiones de tipos",
            ],
            estimated_minutes=60,
            order=1,
        )
        db.add(lesson1_2)
        db.flush()
        
        resource1_2_1 = Resource(
            lesson_id=lesson1_2.id,
            type="video",
            source="youtube",
            title="Python Variables and Data Types",
            url="https://www.youtube.com/watch?v=gCCVsvgR2KU",
            external_id="gCCVsvgR2KU",
            language="en",
            duration_minutes=20,
            captions_available=True,
            order=0,
        )
        db.add(resource1_2_1)
        
        # Flashcards for lesson 1.2
        flashcards_data = [
            {"front": "¿Qué es una variable en Python?", "back": "Una variable es un nombre que se refiere a un valor almacenado en memoria."},
            {"front": "¿Cuál es el operador de asignación en Python?", "back": "El signo igual (=) se usa para asignar valores a variables."},
            {"front": "¿Qué tipo de dato es 3.14 en Python?", "back": "float (número de punto flotante)"},
            {"front": "¿Cómo se convierte un string a entero?", "back": "Usando la función int(), por ejemplo: int('42')"},
            {"front": "¿Qué retorna type(True)?", "back": "<class 'bool'>"},
            {"front": "¿Son mutables las strings en Python?", "back": "No, las strings son inmutables en Python."},
            {"front": "¿Qué operador se usa para concatenar strings?", "back": "El operador + se usa para concatenar strings"},
            {"front": "¿Qué es None en Python?", "back": "None es un valor especial que representa la ausencia de valor"},
        ]
        
        for card_data in flashcards_data:
            flashcard = Flashcard(
                lesson_id=lesson1_2.id,
                front=card_data["front"],
                back=card_data["back"],
            )
            db.add(flashcard)
        
        logger.info(f"Created {len(flashcards_data)} flashcards")
        
        # Module 2: Estructuras de control
        module2 = Module(
            goal_id=goal.id,
            title="Estructuras de control y funciones",
            description="Controlar el flujo del programa con condicionales y bucles",
            outcomes=[
                "Usar condicionales if/elif/else",
                "Implementar bucles for y while",
                "Definir y llamar funciones",
            ],
            week_number=2,
            order=1,
        )
        db.add(module2)
        db.flush()
        
        lesson2_1 = Lesson(
            module_id=module2.id,
            title="Condicionales en Python",
            description="Tomar decisiones en el código con if/elif/else",
            outcomes=[
                "Usar operadores de comparación",
                "Implementar condicionales simples y compuestos",
                "Combinar condiciones con and/or",
            ],
            estimated_minutes=50,
            order=0,
        )
        db.add(lesson2_1)
        db.flush()
        
        resource2_1_1 = Resource(
            lesson_id=lesson2_1.id,
            type="video",
            source="youtube",
            title="Python If Else Statements",
            url="https://www.youtube.com/watch?v=DZwmZ8Usvnk",
            external_id="DZwmZ8Usvnk",
            language="en",
            duration_minutes=18,
            captions_available=True,
            order=0,
        )
        db.add(resource2_1_1)
        
        # Module 3: Análisis de datos con Pandas
        module3 = Module(
            goal_id=goal.id,
            title="Análisis de datos con Pandas",
            description="Manipular y analizar datos con la biblioteca Pandas",
            outcomes=[
                "Cargar datos desde archivos CSV y Excel",
                "Explorar y limpiar datos",
                "Realizar transformaciones y agregaciones",
            ],
            week_number=8,
            order=2,
        )
        db.add(module3)
        db.flush()
        
        lesson3_1 = Lesson(
            module_id=module3.id,
            title="Introducción a Pandas",
            description="Conceptos básicos de Pandas: DataFrames y Series",
            outcomes=[
                "Crear DataFrames y Series",
                "Seleccionar y filtrar datos",
                "Realizar operaciones básicas",
            ],
            estimated_minutes=75,
            order=0,
        )
        db.add(lesson3_1)
        db.flush()
        
        resource3_1_1 = Resource(
            lesson_id=lesson3_1.id,
            type="video",
            source="youtube",
            title="Pandas Tutorial - Complete Introduction for Beginners",
            url="https://www.youtube.com/watch?v=vmEHCJofslg",
            external_id="vmEHCJofslg",
            language="en",
            duration_minutes=30,
            captions_available=True,
            order=0,
        )
        db.add(resource3_1_1)
        
        # Create quiz for module 1
        quiz1 = Quiz(
            module_id=module1.id,
            title="Quiz: Introducción a Python",
            description="Evalúa tus conocimientos sobre fundamentos de Python",
            passing_score=0.7,
            time_limit_minutes=15,
        )
        db.add(quiz1)
        db.flush()
        
        # Questions for quiz 1
        questions_data = [
            {
                "prompt": "¿Cuál es el tipo de dato de la variable x = 5?",
                "options": ["int", "float", "str", "bool"],
                "correct": "int",
                "explanation": "El número 5 sin punto decimal es un entero (int).",
                "difficulty": "easy",
            },
            {
                "prompt": "¿Qué imprime print(type('Hello'))?",
                "options": ["<class 'str'>", "<class 'int'>", "<class 'list'>", "Hello"],
                "correct": "<class 'str'>",
                "explanation": "type() retorna el tipo de dato. 'Hello' es una string.",
                "difficulty": "easy",
            },
            {
                "prompt": "¿Cuál operador se usa para la división entera en Python?",
                "options": ["/", "//", "%", "**"],
                "correct": "//",
                "explanation": "El operador // realiza división entera, descartando el resto.",
                "difficulty": "medium",
            },
            {
                "prompt": "¿Qué valor retorna bool('') (string vacío)?",
                "options": ["True", "False", "None", "Error"],
                "correct": "False",
                "explanation": "Un string vacío se evalúa como False en Python.",
                "difficulty": "medium",
            },
            {
                "prompt": "¿Cuál es la forma correcta de comentar en Python?",
                "options": ["// comentario", "# comentario", "/* comentario */", "-- comentario"],
                "correct": "# comentario",
                "explanation": "Python usa # para comentarios de una línea.",
                "difficulty": "easy",
            },
            {
                "prompt": "¿Qué hace la función len()?",
                "options": ["Retorna la longitud de un objeto", "Crea una lista", "Convierte a entero", "Imprime en consola"],
                "correct": "Retorna la longitud de un objeto",
                "explanation": "len() retorna el número de elementos en un objeto (string, lista, etc.).",
                "difficulty": "easy",
            },
            {
                "prompt": "¿Cuál es el resultado de 2 ** 3?",
                "options": ["5", "6", "8", "9"],
                "correct": "8",
                "explanation": "El operador ** es exponenciación. 2³ = 8.",
                "difficulty": "medium",
            },
            {
                "prompt": "¿Qué estructura de datos es ordenada y mutable?",
                "options": ["list", "tuple", "set", "frozenset"],
                "correct": "list",
                "explanation": "Las listas son ordenadas y mutables (pueden modificarse).",
                "difficulty": "medium",
            },
            {
                "prompt": "¿Cuál es la salida de print(5 == '5')?",
                "options": ["True", "False", "5", "Error"],
                "correct": "False",
                "explanation": "5 (int) y '5' (str) son de diferentes tipos, por lo que no son iguales.",
                "difficulty": "hard",
            },
            {
                "prompt": "¿Qué palabra clave se usa para definir una función?",
                "options": ["function", "def", "func", "define"],
                "correct": "def",
                "explanation": "En Python se usa 'def' para definir funciones.",
                "difficulty": "easy",
            },
        ]
        
        for idx, q_data in enumerate(questions_data):
            question = Question(
                quiz_id=quiz1.id,
                type="multiple_choice",
                prompt=q_data["prompt"],
                options=q_data["options"],
                correct_answer=q_data["correct"],
                explanation=q_data["explanation"],
                bloom_level="understand",
                difficulty=q_data["difficulty"],
                points=1,
                order=idx,
            )
            db.add(question)
        
        logger.info(f"Created quiz with {len(questions_data)} questions")
        
        db.commit()
        
        logger.info("✅ Database seeded successfully!")
        logger.info("\n" + "="*50)
        logger.info("Demo User Credentials:")
        logger.info("Email: demo@example.com")
        logger.info("Password: Demo123!")
        logger.info("="*50 + "\n")
        
    except Exception as e:
        logger.error(f"Error seeding database: {e}")
        db.rollback()
        raise
    
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

