import os
import socket
import time
from datetime import datetime

def main():
    print("=" * 50)
    print("Nightly Python Job Started")
    print("=" * 50)

    # Current timestamp
    print(f"Start Time : {datetime.now()}")

    # Pod/Container hostname
    print(f"Hostname   : {socket.gethostname()}")

    # Environment variable (if configured)
    env = os.getenv("ENVIRONMENT", "Not Set")
    print(f"Environment: {env}")

    print("\nPerforming some work...")

    # Simulate processing
    for i in range(1, 6):
        print(f"Processing step {i}/5...")
        time.sleep(2)

    print("\nJob completed successfully.")
    print(f"End Time   : {datetime.now()}")

if __name__ == "__main__":
    main()
