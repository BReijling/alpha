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
        all_recipients: list[str] = []
        if self.to:
            all_recipients.extend(
                self._organize_recipients(self.to)
                if isinstance(self.to, list)
                else [self.to]
            )
        if self.cc:
            all_recipients.extend(
                self._organize_recipients(self.cc)
                if isinstance(self.cc, list)
                else [self.cc]
            )
        if self.bcc:
            all_recipients.extend(
                self._organize_recipients(self.bcc)
                if isinstance(self.bcc, list)
                else [self.bcc]
            )
        return all_recipients

    def _organize_recipients(
        self, *addresses: str | list[str] | None
    ) -> list[str]:
        recipients: list[str] = []
        for address in addresses:
            if not address:
                continue
            if isinstance(address, str):
                recipients.append(address)
                continue
            parsed_addresses = getaddresses(address)
            recipients.extend([email for _, email in parsed_addresses])
        return recipients
