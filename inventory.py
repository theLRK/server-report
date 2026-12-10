import csv
import json


def load_servers(filepath="servers.json"):
    """Load server inventory from a JSON file."""
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: {filepath} not found.")
        return None


def count_statuses(servers):
    """Count running and stopped servers."""
    running = 0
    stopped = 0
    for server in servers:
        status = server.get("status")
        if status == "running":
            running += 1
        elif status == "stopped":
            stopped += 1
    return running, stopped


def find_missing_owner(servers):
    """Return names of servers missing an owner tag."""
    missing = []
    for server in servers:
        tags = server.get("tags", {})
        if not tags.get("owner"):
            missing.append(server["name"])
    return missing


def flag_high_cpu(servers, threshold=80):
    """Return servers using threshold% CPU or more."""
    flagged = []
    for server in servers:
        if server.get("cpu", 0) >= threshold:
            flagged.append(server)
    return flagged


def save_report(flagged_servers, filepath="report.csv"):
    """Save flagged servers to a CSV file."""
    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "env", "status", "cpu"])
        for server in flagged_servers:
            writer.writerow([
                server["name"],
                server["env"],
                server["status"],
                server["cpu"],
            ])


def main():
    servers = load_servers()
    if servers is None:
        return

    running, stopped = count_statuses(servers)
    missing_owner = find_missing_owner(servers)
    high_cpu = flag_high_cpu(servers)

    high_cpu_names = [server["name"] for server in high_cpu]

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing_owner)}")
    print(f"High CPU (80%+): {', '.join(high_cpu_names)}")

    save_report(high_cpu)
    print("Report saved to report.csv")


if __name__ == "__main__":
    main()
