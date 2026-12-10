import os

TEXT = "It printed the test page perfectly, then saw my boarding pass, checked the departure time, and chose violence."
LIMIT = 160


def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "the excuse works as one spoken line"
    assert text.endswith("violence."), "the punchline lands last, with nothing after it"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
