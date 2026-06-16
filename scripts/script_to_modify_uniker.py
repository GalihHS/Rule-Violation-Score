import sys

def truncate_file(input_path, output_path, max_lines=113624):
    with open(input_path, "r", encoding="utf-8") as fin, \
         open(output_path, "w", encoding="utf-8") as fout:

        for i, line in enumerate(fin):
            if i >= max_lines:
                break
            fout.write(line)

    print(f"Done: kept first {max_lines} lines from {input_path} → {output_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python truncate_file.py <input_file> <output_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    truncate_file(input_file, output_file)