def test_message_recipients_organize_recipients():
    from alpha.infra.models.message_recipients import MessageRecipients

    recipients = MessageRecipients(
        to=["Recipient <recipient@example.com>", "recipient2@example.com"],
        cc=["cc@example.com"],
        bcc=["bcc@example.com"],
    )

    assert recipients.get_to == (
        "Recipient <recipient@example.com>, recipient2@example.com"
    )
    assert recipients.get_cc == "cc@example.com"
    assert recipients.get_bcc == "bcc@example.com"
    assert recipients.get_all == [
        "recipient@example.com",
        "recipient2@example.com",
        "cc@example.com",
        "bcc@example.com",
    ]
