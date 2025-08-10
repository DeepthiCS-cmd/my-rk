import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <your-name>")
        return
    name = sys.argv[1]
    print(f"Hello, {name}! Welcome to your Python CLI tool.")

if __name__ == "__main__":
    main()