import json

OUTPUT_PATH = "parsed.json"

def parse(raw):
    return raw

def main():
    """Parse the raw JSON from mytimetable into a more useful object.
    """

    with open("raw.json", "r", encoding="utf-8") as file:
        raw = json.load(file)

    parsed = parse(raw)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(parsed, file, indent=4)

if __name__ == "__main__":
    main()