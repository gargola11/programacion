# ── DATOS DEL PROYECTO ──────────────────────────────────────
nombre_proyecto = "BODYRHYTHM"

descripcion = """
Plataforma web que facilita a las personas mejorar su condición física mediante
planes de entrenamiento personalizados, planes alimenticios y seguimiento de su progreso.
"""

tecnologias = ["Django", "React", "MySQL"]

integrantes = [
    "Jose Fernando",
    "Juan David Gil",
    "Kevin Ramirez"
]

funcionalidades = [
    "Registro e inicio de sesión de usuarios",
    "Planes de entrenamiento personalizados",
    "Planes alimenticios adaptados a los objetivos del usuario",
    "Seguimiento del progreso físico",
    "Visualización de rutinas y recomendaciones",
    "Panel de administración para gestionar usuarios y planes"
]

estado = "En construccion"

# ── TAREAS DEL EQUIPO ────────────────────────────────────────
tareas_completadas = [
    "Definición de la idea del proyecto",
    "Diseño de la base de datos",
    "Creación del repositorio en GitHub",
    "Configuración inicial de Django",
    "Configuración inicial de React"
]

tareas_pendientes = [
    "Implementar autenticación de usuarios",
    "Conectar frontend con backend",
    "Implementar planes alimenticios dinámicos",
    "Desplegar la aplicación",
    "Realizar pruebas finales"
]

tareas_en_progreso = [
    "Diseño de interfaces de usuario",
    "Desarrollo del módulo de ejercicios",
    "Integración de la base de datos MySQL"
]

# ── FUNCIONES ────────────────────────────────────────────────
def mostrar_info():
    print("=" * 45)
    print(f"  PROYECTO: {nombre_proyecto}")
    print("=" * 45)
    print(f"  Descripcion : {descripcion}")
    print(f"  Estado      : {estado}")
    print(f"  Tecnologias : {', '.join(tecnologias)}")
    print(f"  Integrantes : {', '.join(integrantes)}")

def mostrar_funcionalidades():
    print("\n  FUNCIONALIDADES:")
    for i, f in enumerate(funcionalidades, 1):
        print(f"    {i}. {f}")

def mostrar_tareas():
    print("\n  TAREAS COMPLETADAS:")
    for t in tareas_completadas:
        print(f"    [x] {t}")

    print("\n  EN PROGRESO:")
    for t in tareas_en_progreso:
        print(f"    [~] {t}")

    print("\n  PENDIENTES:")
    for t in tareas_pendientes:
        print(f"    [ ] {t}")

    total = len(tareas_completadas) + len(tareas_pendientes) + len(tareas_en_progreso)

    print(f"\n  Total tareas: {total} | Completadas: {len(tareas_completadas)}")

# ── EJECUTAR ─────────────────────────────────────────────────
mostrar_info()
mostrar_funcionalidades()
mostrar_tareas()
print("\n" + "=" * 45)