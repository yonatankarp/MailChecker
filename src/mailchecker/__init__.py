import argparse
import re
from email import message_from_bytes
from email.message import EmailMessage
from email.policy import default
from html.parser import HTMLParser
from pathlib import Path

URL = re.compile(r"https?://[^\s<>\"]+")


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        href = dict(attrs).get("href")
        if tag == "a" and href and href.startswith(("http://", "https://")):
            self.links.append(href)


def read_email(path: Path) -> EmailMessage:
    return message_from_bytes(path.read_bytes(), policy=default)


def get_sender(msg: EmailMessage) -> str:
    return str(msg["From"] or "(unknown)")


def get_subject(msg: EmailMessage) -> str:
    return str(msg["Subject"] or "(no subject)")


def get_links(msg: EmailMessage) -> list[str]:
    links: list[str] = []
    for part in msg.walk():
        if part.get_content_type() == "text/plain":
            text = str(part.get_content())
            links += [url.rstrip(".,;:!?)'") for url in URL.findall(text)]
        elif part.get_content_type() == "text/html":
            parser = LinkParser()
            parser.feed(str(part.get_content()))
            links += parser.links
    return list(dict.fromkeys(links))


def main() -> None:
    arg_parser = argparse.ArgumentParser(
        description="Print the sender, subject and links of .eml files."
    )
    arg_parser.add_argument("files", nargs="+", type=Path, metavar="FILE")
    for path in arg_parser.parse_args().files:
        if not path.is_file():
            arg_parser.error(f"not a file: {path}")
        msg = read_email(path)
        print(f"== {path.name}")
        print(f"From:    {get_sender(msg)}")
        print(f"Subject: {get_subject(msg)}")
        print("Links:")
        for link in get_links(msg) or ["(none)"]:
            print(f"  {link}")
        print()
