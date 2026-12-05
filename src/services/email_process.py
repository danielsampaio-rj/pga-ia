from typing import Any

from src.core.database_core import DatabaseConnect
from src.integracoes import imap as email_parser
from src.utils.regex_utils import is_admission_related


class EmailProcessService:
    def __init__(
        self,
        imap_client: email_parser.ImapFunctions | None = None,
        database: DatabaseConnect | None = None,
    ):
        self.imap_client = imap_client or email_parser.ImapFunctions(
            domain=email_parser.DOMINIO,
            email=email_parser.EMAIL,
            senha=email_parser.SENHA,
        )
        self.database = database if database is not None else DatabaseConnect()

    def buscar_emails_admissao(self) -> list[dict[str, Any]]:
        """Busca mensagens completas e retorna apenas as de admissão."""
        try:
            if not self.imap_client.init_connect():
                raise ConnectionError("Não foi possível conectar à caixa de e-mail.")

            return [
                email
                for email in self.imap_client.fetch_all()
                if is_admission_related(email.get("assunto_mensagem"))
            ]
        finally:
            self.imap_client.logout()

    def salvar_emails_fila(
        self, emails: list[dict[str, Any]] | None = None
    ) -> list[int]:
        """Salva os e-mails de admissão ainda ausentes da fila e retorna seus IDs."""
        if emails is None:
            emails = self.buscar_emails_admissao()

        if self.database.engine is None and not self.database.init_engine():
            raise ConnectionError("Não foi possível conectar ao banco de dados.")

        ids_existentes = {
            str(row["email_message_id"])
            for row in self.database.ler_emails_fila()
        }
        ids_criados = []

        for email in emails:
            if not is_admission_related(email.get("assunto_mensagem")):
                continue

            message_id = str(email["id_mensagem"])
            if message_id in ids_existentes:
                continue

            id_criado = self.database.inserir_email_fila(
                email_message_id=message_id,
                email_remetente=email["remetente_mensagem"],
                email_assunto=email["assunto_mensagem"],
                email_recebido_em=email["data_hora_mensagem"],
            )
            ids_criados.append(id_criado)
            ids_existentes.add(message_id)

        return ids_criados
