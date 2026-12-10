
import csv
import sys

def validate_data(input_file, output_file):
    valid_rows = []
    invalid_count = 0

    with open(input_file, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if (
                row["run_id"]
                and row["stage"] in ["received", "processing", "shipped", "complete"]
                and row["status"] in ["pending", "open", "closed"]
                and row["duration_seconds"].isdigit()
                and row["version"] in [
                    "Version 1", "Version 2", "Version 3",
                    "Version 4", "Version 5"
                ]
            ):
                valid_rows.append(row)
            else:
                invalid_count += 1

    with open(output_file, "w", newline="") as file:
        fields = ["run_id", "stage", "status",
                  "duration_seconds", "version"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(valid_rows)

    print("Validation Completed!")
    print("Valid Records:", len(valid_rows))
    print("Invalid Records:", invalid_count)

if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else "input.csv"
    destination = sys.argv[2] if len(sys.argv) > 2 else "output.csv"
    validate_data(source, destination)
