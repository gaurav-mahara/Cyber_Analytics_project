
import hashlib
import os
import json
from datetime import datetime

BASELINE_FILE = "baseline.json"
REPORT_FILE = "integrity_report.txt"


# Function to calculate SHA-256 hash
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


# Create original hash records
def create_baseline(file_path):
    file_hash = calculate_hash(file_path)

    data = {
        "file_path": os.path.abspath(file_path),
        "sha256": file_hash
    }

    with open(BASELINE_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print("\nOriginal hash saved successfully!")
    print("SHA-256:", file_hash)


# Verify file integrity
def verify_integrity(file_path):

    if not os.path.exists(BASELINE_FILE):
        print("\nBaseline not found!")
        print("Creating original baseline...")
        create_baseline(file_path)
        return

    with open(BASELINE_FILE, "r") as file:
        original_data = json.load(file)

    original_hash = original_data["sha256"]

    current_hash = calculate_hash(file_path)

    print("\nOriginal Hash:", original_hash)
    print("Current Hash :", current_hash)

    if original_data["file_path"] != os.path.abspath(file_path):
        status = "DIFFERENT FILE"
    elif original_hash == current_hash:
        status = "INTEGRITY VERIFIED"
    else:
        status = "FILE MODIFIED"

    print("\nVerification Result:", status)

    with open(REPORT_FILE, "a") as report:
        report.write("\nDate: " + str(datetime.now()))
        report.write("\nFile: " + file_path)
        report.write("\nStatus: " + status)
        report.write("\nOriginal Hash: " + original_hash)
        report.write("\nCurrent Hash: " + current_hash)
        report.write("\n" + "-" * 50 + "\n")


# Main program
def main():

    print("================================")
    print("   FILE INTEGRITY VERIFICATION")
    print("================================")

    file_path = input("\nEnter file path: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("\nError: File does not exist!")
        return

    verify_integrity(file_path)


if __name__ == "__main__":
    main()
