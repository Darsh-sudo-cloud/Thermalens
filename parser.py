import sys

MAX_RAW = 1023      # Arduino analogRead range is 0 to 1023
MIN_TEMP_C = -40.0  # TMP36 operating range
MAX_TEMP_C = 125.0


def parse_line(line):
    """Turn one 'temp,raw' line into (temp_c, raw). Return None if it's bad."""
    parts = line.strip().split(",")
    if len(parts) != 2:
        return None
    try:
        temp = float(parts[0])
        raw = int(parts[1])
    except ValueError:
        return None
    if not MIN_TEMP_C <= temp <= MAX_TEMP_C:
        return None
    if not 0 <= raw <= MAX_RAW:
        return None
    return temp, raw


def read_readings(filename):
    """Yield valid (temp_c, raw) pairs from a file, skipping bad lines."""
    skipped = 0
    with open(filename, "r") as f:
        for line_number, line in enumerate(f, start=1):
            if not line.strip():
                continue  # ignore blank lines
            reading = parse_line(line)
            if reading is None:
                skipped += 1
                print(f"Line {line_number}: skipped malformed data: {line.strip()!r}")
            else:
                yield reading
    print(f"Done. Skipped {skipped} malformed line(s).")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python parser.py sample_readings.txt")
        sys.exit(1)
    for temp, raw in read_readings(sys.argv[1]):
        print(f"{temp:6.1f} C   raw={raw}")