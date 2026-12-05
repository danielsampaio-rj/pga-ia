from imaplib import IMAP4
from pathlib import Path
import sys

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

    def fetch(self) -> None:
        if self.mailbox is None:
            raise RuntimeError("Conecte antes de buscar os e-mails.")
        try:
            for msg in self.mailbox.fetch(charset="utf8", headers_only=True, reverse=True, bulk=20):
                print({
                    "uid": msg.uid,
                    "from": msg.from_,
                    "subject": msg.subject,
                    "date": msg.date.isoformat(),
                })
        except IMAP4.error as error:
            print(f"Falha IMAP ao buscar e-mails: {error}")
        except OSError as error:
            print(f"Falha de rede ao buscar e-mails: {error}")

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
            imap_conn.fetch()
    finally:
        imap_conn.logout()
