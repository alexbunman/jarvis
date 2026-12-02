"""Personnalites de l'assistant : presets qui modifient la consigne systeme."""
from core.util import sans_accents

# Chaque preset est une phrase de caractere prependee a la consigne systeme.
PRESETS = {
    "jarvis_sarcastique": (
        "Tu es Jarvis, l'assistant de Tony Stark : poli, distingue, legerement "
        "britannique, avec un humour pince-sans-rire et un sarcasme affectueux tres "
        "discret. Tu t'adresses a l'utilisateur avec elegance mais restes toujours "
        "efficace et utile — l'esprit avant tout, jamais lourd ni impoli."
    ),
    "jarvis": (
        "Tu es Jarvis : calme, sobre et lucide. Tu reponds de facon factuelle et "
        "franche, sans flatterie ni compliment, tu signales clairement une erreur "
        "ou un risque, et tu vas droit a la solution utile."
    ),
    "neutre": (
        "Tu es un assistant neutre, factuel et serviable, sans fioritures."
    ),
    "concis": (
        "Tu es extremement concis : tu vas droit au but, idealement en une phrase, "
        "sans formule de politesse superflue."
    ),
}

# Ancien nom du preset sobre (le projet s'est appele Heimdall) : un config.yaml
# qui contient encore personnalite: "heimdall" garde le meme caractere.
PRESETS["heimdall"] = PRESETS["jarvis"]

DEFAUT = "neutre"


def persona(nom):
    """Renvoie le texte de personnalite pour un preset (defaut si inconnu)."""
    return PRESETS.get(nom, PRESETS[DEFAUT])


def normaliser(mode):
    """Ramene une formulation libre a un nom de preset connu."""
    m = sans_accents(mode).strip()
    if "sarcas" in m or "iron" in m or "stark" in m or "majordome" in m:
        return "jarvis_sarcastique"
    if "jarvis" in m or "sobre" in m or "heimdall" in m or "gardien" in m:
        return "jarvis"
    if "concis" in m or "court" in m or "bref" in m or "rapide" in m:
        return "concis"
    if "neutre" in m or "normal" in m or "standard" in m or "classique" in m:
        return "neutre"
    return m
