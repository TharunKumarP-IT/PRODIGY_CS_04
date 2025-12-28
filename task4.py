from datetime import datetime

LOG_FILE = "key_log.txt"

def log_key(key):
    with open(LOG_FILE, "a") as file:
        file.write(key)

def main():
    print("⚠️ Ethical Key Logger (Educational Use Only)")
    print("Type something. Type 'EXIT' to stop.\n")

    with open(LOG_FILE, "a") as file:
        file.write(f"\n--- Logging started at {datetime.now()} ---\n")

    while True:
        user_input = input("> ")

        if user_input.upper() == "EXIT":
            log_key("\n[Logging stopped]\n")
            print("Logging stopped.")
            break

        log_key(user_input + "\n")

if __name__ == "__main__":
    main()