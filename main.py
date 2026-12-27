import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    text = "Thank you for leaving two drops in the pot; your contribution to office hydration is deeply humbling."
    output_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
    except (OSError, PermissionError):
        # Fallback for local testing / environments where /output is read-only
        fallback_dir = os.path.dirname(os.path.abspath(__file__))
        fallback_path = os.path.join(fallback_dir, "entry.txt")
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
