CATALOG = [
    {"key": "foundation", "title": "Fundamentos técnicos", "description": "Condução, passe e domínio para construir confiança com a bola.", "duration_minutes": 35, "focus": "Técnica"},
    {"key": "conditioning", "title": "Condicionamento de jogo", "description": "Esforços progressivos para desenvolver sua base física.", "duration_minutes": 30, "focus": "Condicionamento"},
    {"key": "mobility", "title": "Mobilidade e recuperação", "description": "Movimentos leves para cuidar do corpo entre sessões.", "duration_minutes": 20, "focus": "Recuperação"},
]


def template_by_key(key: str):
    return next((item for item in CATALOG if item["key"] == key), None)

