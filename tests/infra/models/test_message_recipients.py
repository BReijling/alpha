from alpha.infra.models.message_recipients import MessageRecipients


def test_message_recipients_get_recipients():
    recipients = MessageRecipients(
        to=["Recipient <recipient@example.com>", "recipient2@example.com"],
        cc=["cc@example.com"],
        bcc=["bcc@example.com"],
        reply_to="replyto@example.com",
    )

    assert recipients.get_to == (
        "Recipient <recipient@example.com>, recipient2@example.com"
    )
    assert recipients.get_cc == "cc@example.com"
    assert recipients.get_bcc == "bcc@example.com"


def test_message_recipients_get_reply_to():
    recipients = MessageRecipients(reply_to="replyto@example.com")

    assert recipients.get_reply_to == "replyto@example.com"


def test_message_recipients_get_reply_to_none():
    recipients = MessageRecipients()

    assert recipients.get_reply_to == ""


def test_message_recipients_get_all_empty():
    recipients = MessageRecipients()

    assert recipients.get_all == []


def test_message_recipients_get_all_with_recipients():
    recipients = MessageRecipients(
        to=["recipient@example.com"],
        cc=["cc@example.com"],
        bcc=["bcc@example.com"],
    )

    assert recipients.get_all == [
        "recipient@example.com",
        "cc@example.com",
        "bcc@example.com",
    ]

    recipients2 = MessageRecipients(
        to=["Example <recipient@example.com>"],
    )

    assert recipients2.get_all == ["recipient@example.com"]
