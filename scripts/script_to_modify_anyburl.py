import sys

def parse_predictions(line):
    """
    Extract (prediction, score) pairs from a Heads/Tails line.
    """
    parts = line.strip().split()
    pairs = []

    # Skip the first token ("Heads:" or "Tails:")
    tokens = parts[1:]

    # Group into (prediction, score)
    for i in range(0, len(tokens), 2):
        try:
            pred = tokens[i]
            score = tokens[i + 1]
            pairs.append((pred, score))
        except IndexError:
            break

    return pairs


def process_file(input_path, output_path):
    with open(input_path, 'r') as f:
        lines = f.readlines()

    with open(output_path, 'w') as out:
        i = 0
        while i < len(lines):
            line = lines[i].strip()

            # Skip empty lines
            if not line:
                i += 1
                continue

            # First line: subject relation object
            parts = line.split()
            if len(parts) < 3:
                i += 1
                continue

            subject, relation, obj = parts[0], parts[1], parts[2]

            # Next lines: Heads and Tails
            heads_line = lines[i + 1]
            tails_line = lines[i + 2]

            heads = parse_predictions(heads_line)
            tails = parse_predictions(tails_line)

            # Write Heads: predicting subject
            for rank, (pred, score) in enumerate(heads, start=1):
                out.write(f"{rank}\t{score}\t{pred}\t{relation}\t{obj}\n")

            # Write Tails: predicting object
            for rank, (pred, score) in enumerate(tails, start=1):
                out.write(f"{rank}\t{score}\t{subject}\t{relation}\t{pred}\n")

            i += 3  # Move to next block


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python script.py input.txt output.txt")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    process_file(input_file, output_file)