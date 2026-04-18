def parse_log_file(file_path):
    logs = []

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            if line:
                logs.append(line)

    return logs