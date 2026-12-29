from email.mime.base import MIMEBase
from pathlib import Path
from typing import Protocol

from alpha.infra.models.message_recipients import MessageRecipients


class EmailSender(Protocol):
    """Email sender interface protocol."""

    def send_email(
        self,
        recipients: MessageRecipients,
        subject: str,
        message: MIMEBase,
    ) -> None:
        """Send an email message.

        Parameters
        ----------
        recipients
            The recipients of the email message.
        subject
            The subject of the email message.
        message
            The email message to be sent.
        """
        ...

    def send_text_email(
        self,
        recipients: MessageRecipients,
        subject: str,
        content: str,
    ) -> None:
        """Send a text email message.

        Parameters
        ----------
        recipients
            The recipients of the email message.
        subject
            The subject of the email message.
        content
            The content of the email message.
        """
        ...

    def send_html_email(
        self,
        recipients: MessageRecipients,
        subject: str,
        html_content: str,
        attachments: list[tuple[str, Path]] | None = None,
    ) -> None:
        """Send an HTML email message.

        Parameters
        ----------
        recipients
            The recipients of the email message.
        subject
            The subject of the email message.
        html_content
            The HTML content of the email message.
        attachments
            The list of attachments for the email message.
        """
        ...
