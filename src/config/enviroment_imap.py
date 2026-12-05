import os
from dotenv import load_dotenv

load_dotenv()

DOMAIN_IMAP = os.getenv("DOMAIN_IMAP")
EMAIL_IMAP = os.getenv("EMAIL_IMAP")
SENHA_IMAP = os.getenv("SENHA_IMAP")


