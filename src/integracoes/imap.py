from imaplib import IMAP4
from pathlib import Path
import sys
from typing import Any

from imap_tools import MailBox

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import enviroment_imap

EMAIL = enviroment_imap.EMAIL_IMAP
SENHA = enviroment_imap.SENHA_IMAP
DOMINIO = enviroment_imap.DOMAIN_IMAP

class ImapFunctions:
    def __init__(self, domain: str, email: str, senha: str):
        self.domain = domain
        self.email = email
        self.senha = senha
        self.mailbox: MailBox | None = None

    def init_connect(self) -> bool:
        try:
            self.mailbox = MailBox(self.domain).login(self.email, self.senha)
        except IMAP4.error as error:
            print(f"Falha na autenticação IMAP: {error}")
            return False
        except OSError as error:
            print(f"Falha de rede ao conectar ao servidor IMAP: {error}")
            return False

        print("Conexão bem sucedida!")
        return True

    def fetch_header(self) -> list[dict[str, Any]]:
        """Busca metadados das mensagens sem baixar corpo ou anexos."""
        if self.mailbox is None:
            raise RuntimeError("Conecte antes de buscar os e-mails.")

        headers: list[dict[str, Any]] = []
        try:
            for msg in self.mailbox.fetch(
                charset="utf8", headers_only=True, reverse=True, bulk=20
            ):
                headers.append({
                    "id_mensagem": msg.uid,
                    "assunto_mensagem": msg.subject,
                    "remetente_mensagem": msg.from_,
                    "data_hora_mensagem": msg.date,
                })
        except IMAP4.error as error:
            print(f"Falha IMAP ao buscar e-mails: {error}")
        except OSError as error:
            print(f"Falha de rede ao buscar e-mails: {error}")
        return headers

    def fetch_all(self) -> list[dict[str, Any]]:
        """Busca mensagens completas e seus anexos no formato da spec email_parser."""
        if self.mailbox is None:
            raise RuntimeError("Conecte antes de buscar os e-mails.")

        messages: list[dict[str, Any]] = []
        try:
            for msg in self.mailbox.fetch(
                charset="utf8", headers_only=False, reverse=True, bulk=20
            ):
                attachments = [
                    {
                        "nome_arquivo": att.filename,
                        "id_arquivo": att.content_id,
                        "tipo_arquivo": att.content_type,
                        "tamanho_arquivo": att.size,
                    }
                    for att in msg.attachments
                ]
                messages.append({
                    "id_mensagem": msg.uid,
                    "assunto_mensagem": msg.subject,
                    "remetente_mensagem": msg.from_,
                    "data_hora_mensagem": msg.date,
                    "status": "aguardando processamento",
                    "corpo_texto": msg.text,
                    "corpo_html": msg.html,
                    "anexos": attachments,
                })
        except IMAP4.error as error:
            print(f"Falha IMAP ao buscar e-mails: {error}")
        except OSError as error:
            print(f"Falha de rede ao buscar e-mails: {error}")
        return messages

    def fetch_attachment_payloads(self, message_id: str) -> list[dict[str, Any]]:
        """Baixa os payloads dos anexos de uma mensagem identificada pelo UID."""
        if self.mailbox is None:
            raise RuntimeError("Conecte antes de buscar os e-mails.")

        attachments: list[dict[str, Any]] = []
        try:
            for msg in self.mailbox.fetch(
                uid_list=message_id,
                charset="utf8",
                headers_only=False,
                reverse=False,
                bulk=1,
            ):
                attachments.extend(
                    {
                        "nome_arquivo": att.filename,
                        "payload_arquivo": att.payload,
                        "id_arquivo": att.content_id,
                        "tipo_arquivo": att.content_type,
                        "tamanho_arquivo": att.size,
                    }
                    for att in msg.attachments
                )
        except IMAP4.error as error:
            print(f"Falha IMAP ao buscar anexos: {error}")
        except OSError as error:
            print(f"Falha de rede ao buscar anexos: {error}")
        return attachments

    def logout(self) -> None:
        if self.mailbox is not None:
            try:
                self.mailbox.logout()
            finally:
                self.mailbox = None


if __name__ == "__main__":
    imap_conn = ImapFunctions(domain=DOMINIO, email=EMAIL, senha=SENHA)
    try:
        if imap_conn.init_connect():
            for header in imap_conn.fetch_header():
                print(header)
    finally:
        imap_conn.logout()
