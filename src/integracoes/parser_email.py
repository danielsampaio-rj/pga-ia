from imap_tools import MailBox, AND

class ImapFunctions:
    def __init__(self, domain: str, email: str, senha: str):
        self.domain = domain,
        self.email = email,
        self.senha = senha

    def init_conect(self) -> dict | None:
