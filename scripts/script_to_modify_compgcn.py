import sys

def fix_file(input_path, output_path):
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        for line in fin:
            parts = line.strip().split("\t")

            # Expecting: rank, score, subj, rel, obj
            if len(parts) != 5:
                # skip malformed lines (or write as-is if you prefer)
                continue

            rank, score, subj, rel, obj = parts

            if rel.endswith("_reverse"):
                # Remove suffix
                rel = rel[:-8]  # remove "_reverse"
                # Swap subject and object

            fout.write(f"{rank}\t{score}\t{subj}\t{rel}\t{obj}\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python fix_preds.py <input_file> <output_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    fix_file(input_file, output_file)