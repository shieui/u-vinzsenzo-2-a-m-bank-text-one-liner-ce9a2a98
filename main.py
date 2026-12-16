"""The account itself texts its owner at 2:07 a.m.

Specifics carry the joke: one absurd purchase, one exact remaining
balance, and rent waiting in the wings. The finished text is held
under the 180-character brief (179 at the gate).
"""

import os

TIME = "2:07 a.m."
PURCHASE = "the $89 light-up karaoke microphone"
BALANCE = "$41.36"


def text_message() -> str:
    message = (
        f"{TIME} — It's me, your balance: {PURCHASE} was bold, "
        f"but we're now performing for {BALANCE} and rent."
    )
    if len(message) > 179:
        raise ValueError(f"text is {len(message)} characters, over the gate")
    # The account must speak for itself, at night, with money named:
    # without those three anchors it is just a generic alert.
    for anchor in ("a.m.", "your balance", "$"):
        if anchor not in message:
            raise ValueError(f"text is missing its anchor: {anchor}")
    if "\n" in message:
        raise ValueError("a bank text is one line")
    return message


def send(message: str) -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    pending = path + ".pending"
    with open(pending, "w", encoding="utf-8", newline="\n") as out:
        out.write(message + "\n")
    os.chmod(pending, 0o644)
    os.replace(pending, path)


if __name__ == "__main__":
    send(text_message())
