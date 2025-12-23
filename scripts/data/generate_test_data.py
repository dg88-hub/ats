import argparse
import sys
import json
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).resolve().parents[2]))

from framework.data_management.data_factory import data_factory
from framework.utilities.logger import log

def generate_data(count: int, output_file: str, type: str):
    """Generate mock data and save to file."""
    data = []
    log.info(f"Generating {count} records of type '{type}'...")
    
    for _ in range(count):
        if type == "patient":
            data.append(data_factory.generate_patient_data())
        elif type == "banking":
            data.append(data_factory.generate_banking_transaction())
        else:
            log.error(f"Unknown data type: {type}")
            return

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=2)
    
    log.info(f"Data saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Test Data")
    parser.add_argument("--count", type=int, default=10, help="Number of records")
    parser.add_argument("--output", type=str, default="resources/test_data/generated.json", help="Output file path")
    parser.add_argument("--type", type=str, choices=["patient", "banking"], required=True, help="Data type")
    
    args = parser.parse_args()
    generate_data(args.count, args.output, args.type)
