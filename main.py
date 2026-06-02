import sys
from reader.pod_reader import PodReader
from processor.pod_processor import PodProcessor

def main():
    if len(sys.argv) < 2:
        return

    file_name = sys.argv[1]
    reader = PodReader(file_name)
    processor = PodProcessor(reader.pod_reader())
    scene = processor.pod_processor()
    
    print(scene)

if __name__ == "__main__":
    main()