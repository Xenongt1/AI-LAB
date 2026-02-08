import subprocess
import os
import sys

def run_command(command, description):
    print(f"--- Running: {description} ---")
    try:
        # Use sys.executable to ensure we use the same python interpreter
        full_command = [sys.executable] + command
        result = subprocess.run(full_command, capture_output=True, text=True, check=True)
        print(result.stdout)
        if result.stderr:
            print(f"Warning/Error: {result.stderr}")
    except subprocess.CalledProcessError as e:
        print(f"Failed: {description}")
        print(e.stdout)
        print(e.stderr)
        return False
    return True

def main():
    print("🚀 Starting Crop Yield Analysis Pipeline\n")
    
    # Check if we should start docker-compose (simplified check)
    # In a real environment, you might use python-docker or just assume it's up.
    
    # Step 1: Insert Dummy Data
    if not run_command(["insert_dummy_data.py"], "Dummy Data Insertion"):
        print("Pipeline aborted at Step 1.")
        return

    # Step 2: Run ETL Process
    if not run_command(["etl_process.py"], "ETL Process (Aggregation & Health Flagging)"):
        print("Pipeline aborted at Step 2.")
        return

    print("\n✅ Pipeline execution completed successfully!")

if __name__ == "__main__":
    main()
