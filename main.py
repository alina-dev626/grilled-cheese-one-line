import os

ENTRY = 'Butter thick sourdough edge to edge, fill with grated aged cheddar and mozzarella plus a whisper of Dijon, and cook mayo-side down in a cold pan on the lowest heat, 6 minutes a side, pressing once.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
