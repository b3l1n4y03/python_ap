import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Je moet naam geven!")
    else: 
        filename = sys.argv[1]
        try:
            with open(filename, "r") as fh:
                lines = fh.readlines()
                line_counter = 1
                for line in lines:
                    print(f"{line_counter}: {line}")
                    line_counter += 1
        except IOError:
            print("Er is iets fout gelopen.")