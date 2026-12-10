import os

LINE = "Sorry I'm late: my 6-year-old packed my keys in her lunchbox; her teacher just texted a photo of them by her sandwich."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
