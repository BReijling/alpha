import pytest

from alpha.infra.email.smtp_email_sender import SMTPEmailSender


class FakeSMTPConnector:
    def __init__(self, *args, **kwargs):
        self.sent_emails: list[tuple[str, list[str], str]] = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.quit()

    def login(self, username: str, password: str):
        pass

    def sendmail(self, from_addr: str, to_addrs: list[str], msg: str):
        self.sent_emails.append((from_addr, to_addrs, msg))

    def quit(self):
        pass


@pytest.fixture
def fake_smtp_connector(*args, **kwargs):
    return FakeSMTPConnector(*args, **kwargs)


@pytest.fixture
def smtp_username():
    return "user"


@pytest.fixture
def smtp_password():
    return "pass"


@pytest.fixture
def smtp_sender_name():
    return "Sender"


@pytest.fixture
def smtp_sender_email():
    return "sender@example.com"


@pytest.fixture
def test_attachment_file(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("test content")
    return file


@pytest.fixture
def smtp_email_sender(
    fake_smtp_connector,
    smtp_username,
    smtp_password,
    smtp_sender_name,
    smtp_sender_email,
):
    return SMTPEmailSender(
        smtp_connector=fake_smtp_connector,
        username=smtp_username,
        password=smtp_password,
        sender_name=smtp_sender_name,
        sender_email=smtp_sender_email,
    )
