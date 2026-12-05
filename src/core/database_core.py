from datetime import datetime
from typing import Any

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from src.config import enviroment_database

class DatabaseConnect:
    def __init__(self, host: str | None = None, user: str | None = None, passw: str | None = None):
        self.host = host if host is not None else enviroment_database.DATABASE_HOST
        self.user = user if user is not None else enviroment_database.DATABASE_USER
        self.passw = passw if passw is not None else enviroment_database.DATABASE_PASSWORD
        self.engine = None
        self.connect_state = None

    def init_engine(self):
        try:
            if not self.host:
                raise ValueError("DATABASE_HOST não configurado")

            engine = create_engine(URL.create("sqlite+pysqlite", database=self.host))

            self.engine = engine

            test_connect = engine.connect()

            with test_connect as conn:
                print ("conexão estabelecida")
                pass

            self.connect_state = 'listening'

            return True

        except Exception as error:
            print (error)
            return False

    def ler_emails_fila(self) -> list[dict[str, Any]]:
        """Retorna todas as linhas da tabela emails_fila."""
        if self.engine is None:
            raise RuntimeError("Inicialize o engine antes de consultar a fila.")

        with Session(self.engine) as session:
            result = session.execute(
                text(
                    "SELECT id, email_message_id, email_remetente, email_assunto, "
                    "email_recebido_em, tipo_solicitacao, status_processamento "
                    "FROM emails_fila ORDER BY id"
                )
            )
            return [dict(row) for row in result.mappings()]

    def inserir_email_fila(
        self,
        email_message_id: str,
        email_remetente: str,
        email_assunto: str,
        email_recebido_em: datetime,
    ) -> int:
        """Insere um e-mail na fila e retorna o ID da linha criada."""
        if self.engine is None:
            raise RuntimeError("Inicialize o engine antes de inserir na fila.")

        with Session(self.engine) as session:
            result = session.execute(
                text(
                    "INSERT INTO emails_fila "
                    "(email_message_id, email_remetente, email_assunto, "
                    "email_recebido_em, status_processamento) "
                    "VALUES (:email_message_id, :email_remetente, :email_assunto, "
                    ":email_recebido_em, :status_processamento)"
                ),
                {
                    "email_message_id": email_message_id,
                    "email_remetente": email_remetente,
                    "email_assunto": email_assunto,
                    "email_recebido_em": email_recebido_em,
                    "status_processamento": "aguardando processamento",
                },
            )
            session.commit()
            return result.lastrowid
