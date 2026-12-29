import logging
import smtplib
from email.mime.application import MIMEApplication
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.nonmultipart import MIMENonMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from pathlib import Path

from alpha import exceptions
from alpha.infra.models.message_recipients import MessageRecipients


class SMTPEmailSender:
    """SMTP email sender class.

    Provides functionality to send emails via an SMTP server.
    """

    def __init__(
        self,
        smtp_connector: smtplib.SMTP,
        username: str,
        password: str,
        sender_name: str,
        sender_email: str,
    ) -> None:
        """Initialize the SMTP email sender with the provided configuration.

        This class expects an already established SMTP connector and uses it to
        send emails. The used connector should be from the `smtplib.SMTP` or
        `smtplib.SMTP_SSL` classes.

        Parameters
        ----------
        smtp_connector
            The SMTP connector instance.
        username
            The username for SMTP authentication.
        password
            The password for SMTP authentication.
        sender_name
            The name of the sender.
        sender_email
            The email address of the sender.
        """
        self._smtp_connector = smtp_connector
        self._username = username
        self._password = password
        self._sender_name = sender_name
        self._sender_email = sender_email

    def send_email(
        self,
        recipients: MessageRecipients,
        subject: str,
        message: MIMEBase,
    ) -> None:
        """Send an email message via the SMTP server.

        Parameters
        ----------
        recipients
            The recipients of the email message.
        subject
            The subject of the email message.
        message
            The email message to be sent.
        """
        # Set the email headers for subject, from, to, cc, and reply-to
        message["Subject"] = subject
        message["From"] = self._get_sender_email()
        message["To"] = recipients.get_to
        if recipients.get_cc:
            message["Cc"] = recipients.get_cc
        if recipients.get_reply_to:
            message["Reply-To"] = recipients.get_reply_to

        # Remove Bcc and Resent headers to avoid exposing them in the email
        # message headers
        del message["Bcc"]
        del message["Resent-Bcc"]

        # Send the email via the SMTP server
        try:
            with self._smtp_connector as server:
                server.login(self._username, self._password)
                refused = server.sendmail(
                    from_addr=self._get_sender_email(),
                    to_addrs=recipients.get_all,
                    msg=message.as_string(),
                )
                if refused:
                    raise smtplib.SMTPRecipientsRefused(refused)

        except smtplib.SMTPRecipientsRefused as exc:
            msg = (
                "Failed to send email to some recipients with subject "
                f"'{subject}'"
            )
            logging.error(f"{msg}; {exc}")
            raise exceptions.EmailSendFailureException(msg) from exc

        except Exception as exc:
            msg = (
                f"Failed to send email with subject '{subject}' to "
                f"{', '.join(recipients.get_all)}"
            )
            logging.error(f"{msg}; {exc}")
            raise exceptions.EmailSendFailureException(msg) from exc

    def send_text_email(
        self,
        recipients: MessageRecipients,
        subject: str,
        content: str,
    ) -> None:
        """Send a text email message via the SMTP server.

        Parameters
        ----------
        recipients
            The recipients of the email message.
        subject
            The subject of the email message.
        content
            The content of the email message.
        """
        message = MIMEText(content)
        self.send_email(
            recipients=recipients, subject=subject, message=message
        )

    def send_html_email(
        self,
        recipients: MessageRecipients,
        subject: str,
        html_content: str,
        attachments: list[tuple[str, Path]] | None = None,
    ) -> None:
        """Send an HTML email message via the SMTP server.

        Parameters
        ----------
        recipients
            The recipients of the email message.
        subject
            The subject of the email message.
        html_content
            The HTML content of the email message.
        attachments
            The list of attachments for the email message. The list should
            contain tuples of the form (filename, path). A supported image file
            (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".webp") will be
            attached as an image, while other files will be attached as generic
            attachments.
        """
        msg = MIMEMultipart()

        msg_text = MIMEText(html_content, "html")
        msg.attach(msg_text)

        if attachments:
            for filename, path in attachments:
                msg.attach(self._attach_file(msg, filename, path))

        self.send_email(recipients=recipients, subject=subject, message=msg)

    def _get_sender_email(self) -> str:
        return (
            formataddr((self._sender_name, self._sender_email))
            if self._sender_name
            else self._sender_email
        )

    def _attach_file(
        self, msg: MIMEMultipart, filename: str, path: Path
    ) -> MIMENonMultipart:
        """Attach a file to the email message.

        Parameters
        ----------
        msg
            The email message to attach the file to.
        filename
            The name of the file to attach.
        path
            The path to the file to attach.

        Returns
        -------
        MIMENonMultipart
            The attached file as a non-multipart MIME object.
        """
        part: MIMENonMultipart
        if filename.lower().endswith(
            (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".webp")
        ):
            with open(path, "rb") as file:
                part = MIMEImage(file.read())
        else:
            with open(path, "rb") as file:
                part = MIMEApplication(file.read())
        part.add_header(
            "Content-Disposition", f'attachment; filename="{filename}"'
        )
        return part
