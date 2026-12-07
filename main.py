from pod_logic.pod_reader import PodReader
from pod_logic.pod_processor import PodProcessor
import argparse
import json
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required = True)
    args       = parser.parse_args()
    input_file = args.file

    reader    = PodReader(input_file)
    processor = PodProcessor()
    data      = processor.process_pod_data(reader.read_pod_file())

    json_str    = json.dumps(data, indent=4)
    output_file = os.path.splitext(input_file)[0] + '.json'
    with open(output_file, "w") as f:
        f.write(json_str)

if __name__ == "__main__":
    main()