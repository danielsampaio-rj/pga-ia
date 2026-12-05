"""Classificação de assuntos de e-mail relacionados a admissão."""

import re
import unicodedata


def _normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


# Termos isolados com intenção clara e frases em que palavras genéricas ficam
# vinculadas explicitamente a admissão/admissional.
_ADMISSION_PATTERN = re.compile(
    r"\b(?:"
    r"req\s*-\s*adm(?:\s*[-#]?\s*[\w-]+)?|"
    r"adm\s*-\s*[\w-]+|"
    r"admiss(?:ao|ional)\w*|"
    r"comanda(?:\s+(?:de\s+)?admiss(?:ao|ional)\w*)?|"
    r"ficha\s+de\s+admiss(?:ao|ional)\w*|"
    r"(?:solicitacao|ordem|requisicao|processo|inicio|abertura|"
    r"aprovacao|dados|envio|urgente)\s+(?:de\s+)?admiss(?:ao|ional)\w*|"
    r"nova\s+contratacao|solicitacao\s+de\s+contratacao|contratacao|"
    r"inclusao\s+de\s+colaborador|cadastro\s+de\s+colaborador|"
    r"novo\s+(?:colaborador|funcionario)|recontratacao|efetivacao|"
    r"onboarding\s+(?:de\s+)?(?:admissao|colaborador|funcionario)"
    r")\b"
)


def is_admission_related(text: str | None) -> bool:
    """Indica se o texto parece se referir a uma admissão ou contratação."""
    if not text:
        return False
    return _ADMISSION_PATTERN.search(_normalize(text)) is not None
