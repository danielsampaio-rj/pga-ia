import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

# Support both `uv run src/server/main.py` from the repository root and
# `uv run main.py` from inside src/server.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.core.database_core import DatabaseConnect

app = FastAPI(title="PGA IA API")
WEBS_DIR = PROJECT_ROOT / "src" / "webs"

app.mount("/webs", StaticFiles(directory=WEBS_DIR), name="webs")


@app.get("/")
def read_root() -> FileResponse:
    return FileResponse(WEBS_DIR / "index.html")


@app.get("/emails")
def read_emails() -> list[dict]:
    """Retorna os metadados dos e-mails cadastrados na fila."""
    database = DatabaseConnect()
    if not database.init_engine():
        raise HTTPException(
            status_code=503,
            detail="Não foi possível conectar ao banco de dados.",
        )

    try:
        return database.ler_emails_fila()
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Não foi possível ler os e-mails da fila.",
        ) from error


if __name__ == "__main__":
    import socket

    import uvicorn

    host = "127.0.0.1"
    port = 8000

    while True:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            try:
                probe.bind((host, port))
            except OSError:
                port += 1
                continue
            break

    print(f"Servidor PGA IA disponível em http://{host}:{port}")
    uvicorn.run(app, host=host, port=port)
