from pathlib import Path

import pytest

from mailchecker import get_links, get_sender, main, read_email

SAMPLES = Path(__file__).parent.parent / "samples"

EMAIL = """\
From: Ada <ada@work.example>
Subject: Meeting notes
Content-Type: text/plain; charset="utf-8"

The notes are at https://work.example/notes.
"""


def test_prints_sender_subject_and_links(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    path = tmp_path / "notes.eml"
    path.write_text(EMAIL)
    monkeypatch.setattr("sys.argv", ["mailchecker", str(path)])

    main()

    assert capsys.readouterr().out == (
        "== notes.eml\n"
        "From:    Ada <ada@work.example>\n"
        "Subject: Meeting notes\n"
        "Links:\n"
        "  https://work.example/notes\n"
        "\n"
    )


def test_sender_is_from_even_when_reply_to_differs() -> None:
    msg = read_email(SAMPLES / "03-account-alert.eml")

    assert get_sender(msg) == "Example Bank <security@bank.example>"


def test_links_do_not_carry_over_to_the_next_email() -> None:
    assert get_links(read_email(SAMPLES / "01-newsletter.eml"))

    assert get_links(read_email(SAMPLES / "04-dinner.eml")) == []


def test_links_are_decoded_from_quoted_printable() -> None:
    msg = read_email(SAMPLES / "02-receipt.eml")

    assert get_links(msg) == [
        "https://booknook.example/orders/track?order=1182&email=sam",
        "https://booknook.example/help",
    ]
