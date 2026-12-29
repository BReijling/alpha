from dataclasses import dataclass
from email.utils import getaddresses


@dataclass
class MessageRecipients:
    to: str | list[str] | None = None
    cc: str | list[str] | None = None
    bcc: str | list[str] | None = None
    reply_to: str | None = None

    @property
    def get_to(self) -> str:
        if isinstance(self.to, list):
            return ", ".join(self.to)
        return self.to or ""

    @property
    def get_cc(self) -> str:
        if isinstance(self.cc, list):
            return ", ".join(self.cc)
        return self.cc or ""

    @property
    def get_bcc(self) -> str:
        if isinstance(self.bcc, list):
            return ", ".join(self.bcc)
        return self.bcc or ""

    @property
    def get_reply_to(self) -> str:
        return self.reply_to or ""

    @property
    def get_all(self) -> list[str]:
        headers = [self.get_to, self.get_cc, self.get_bcc]
        return [
            address
            for _, address in getaddresses(
                [header for header in headers if header]
            )
            if address
        ]
