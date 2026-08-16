def parse_log(file_path):
    entries = []

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            parts = line.split(",")

            if len(parts) >= 4:
                entry = {
                    "timestamp": parts[0].strip(),
                    "source": parts[1].strip(),
                    "event": parts[2].strip(),
                    "details": ",".join(parts[3:]).strip()
                }

                entries.append(entry)

    return entries
