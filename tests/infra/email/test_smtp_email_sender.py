from email.mime.text import MIMEText

from alpha.infra.models.message_recipients import MessageRecipients


def test_smtp_email_sender_initialization(
    smtp_email_sender,
    fake_smtp_connector,
    smtp_username,
    smtp_password,
    smtp_sender_name,
    smtp_sender_email,
):
    assert smtp_email_sender._smtp_connector == fake_smtp_connector
    assert smtp_email_sender._username == smtp_username
    assert smtp_email_sender._password == smtp_password
    assert smtp_email_sender._sender_name == smtp_sender_name
    assert smtp_email_sender._sender_email == smtp_sender_email


def test_smtp_email_sender_send_email(
    smtp_email_sender,
):
    recipients = MessageRecipients(
        to=["Recipient <recipient@example.com>", "recipient2@example.com"],
        cc=["cc@example.com"],
        bcc=["bcc@example.com"],
        reply_to="replyto@example.com",
    )

    subject = "Test Subject"
    message = MIMEText("Test message")

    smtp_email_sender.send_email(
        recipients=recipients, subject=subject, message=message
    )

    # Check that the email was sent
    sent_emails = smtp_email_sender._smtp_connector.sent_emails

    assert len(sent_emails) == 1
    from_addr, to_addrs, msg = sent_emails[0]
    assert from_addr == smtp_email_sender._get_sender_email()
    assert to_addrs == recipients.get_all
    assert subject in msg
    assert f"Cc: {recipients.get_cc}" in msg
    assert f"Bcc: {recipients.get_bcc}" not in msg
    assert f"Reply-To: {recipients.get_reply_to}" in msg
    assert "Test message" in msg


def test_smtp_email_sender_send_html_email(
    smtp_email_sender,
    test_attachment_file,
):
    sender = smtp_email_sender

    recipients = MessageRecipients(to=["recipient@example.com"])
    subject = "Test Subject"
    html_content = "<p>Test HTML content</p>"
    attachments = [("test.txt", test_attachment_file)]

    sender.send_html_email(
        recipients=recipients,
        subject=subject,
        html_content=html_content,
        attachments=attachments,
    )

    # Check that the email was sent
    sent_emails = smtp_email_sender._smtp_connector.sent_emails

    assert len(sent_emails) == 1
    from_addr, to_addrs, msg = sent_emails[0]
    assert from_addr == smtp_email_sender._get_sender_email()
    assert to_addrs == recipients.get_all
    assert subject in msg
    assert "Content-Type: text/html" in msg
    assert "Test HTML content" in msg
    assert 'attachment; filename="test.txt"' in msg


def test_smtp_email_sender_send_text_email(
    smtp_email_sender,
):
    sender = smtp_email_sender

    recipients = MessageRecipients(to=["recipient@example.com"])
    subject = "Test Subject"
    content = "Test content"

    sender.send_text_email(
        recipients=recipients, subject=subject, content=content
    )

    # Check that the email was sent
    sent_emails = smtp_email_sender._smtp_connector.sent_emails

    assert len(sent_emails) == 1
    from_addr, to_addrs, msg = sent_emails[0]
    assert from_addr == smtp_email_sender._get_sender_email()
    assert to_addrs == recipients.get_all
    assert subject in msg
    assert "Test content" in msg
