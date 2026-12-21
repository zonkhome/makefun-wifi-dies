"""Entry for 'Wi-Fi Dies, One Sentence: The Funny Backup Plan' (make.fun)."""

import os

TEXT = 'When the Wi-Fi dies, I restart the router, then stand in front of the fridge like it might load something better.'


def write_entry(text):
    """Write the entry text to /output/entry.txt, falling back to the
    current directory when /output cannot be created or written."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    write_entry(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
