import os

PARTS = [
    "BTC closes tomorrow at $47,640: ",
    "Waller and Cook defend the Dec 9 hike, ",
    "fading the $51,100 rejection; ",
    "wrong above $51,100.",
]

def main():
    text = "".join(PARTS)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()

