import os

SENTENCE = "⭐☆☆☆☆ \"One star—she forgets her $14 Duolingo Spanish owl subscription since the equinox, but still whispers 'you earned this' at every taco truck.\""

def main():
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (PermissionError, OSError):
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
