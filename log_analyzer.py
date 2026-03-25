"""
Log Analyzer — Parse, filter, and summarize log files.
Handles Apache, Nginx, JSON logs, and custom formats.
Zero dependencies — pure Python stdlib.

Usage:
    python log_analyzer.py access.log
    python log_analyzer.py --format nginx --top 20 access.log
"""

import re
import sys
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

# Common log patterns
PATTERNS = {
    "apache": r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) \S+" (?P<status>\d+) (?P<size>\S+)',
    "nginx": r'(?P<ip>\S+) - \S+ \[(?P<time>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) \S+" (?P<status>\d+) (?P<size>\d+)',
    "json": None,  # handled separately
}


def parse_line(line, fmt="apache"):
    if fmt == "json":
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            return None

    pattern = PATTERNS.get(fmt, PATTERNS["apache"])
    match = re.match(pattern, line)
    return match.groupdict() if match else None


def analyze_logs(filepath, fmt="apache", top_n=10):
    path = Path(filepath)
    if not path.exists():
        print(f"File not found: {filepath}")
        return

    ips = Counter()
    paths = Counter()
    statuses = Counter()
    methods = Counter()
    errors = []
    total = 0
    total_bytes = 0

    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            entry = parse_line(line, fmt)
            if not entry:
                continue

            total += 1
            ips[entry.get("ip", "unknown")] += 1
            paths[entry.get("path", "/")] += 1
            statuses[entry.get("status", "?")] += 1
            methods[entry.get("method", "?")] += 1

            size = entry.get("size", "0")
            if size != "-":
                try:
                    total_bytes += int(size)
                except ValueError:
                    pass

            status = str(entry.get("status", ""))
            if status.startswith(("4", "5")):
                errors.append(entry)

    # Report
    print(f"\n{'='*50}")
    print(f"LOG ANALYSIS: {filepath}")
    print(f"{'='*50}")
    print(f"\nTotal requests: {total:,}")
    print(f"Total data transferred: {total_bytes / 1024 / 1024:.1f} MB")
    print(f"Unique IPs: {len(ips):,}")
    print(f"Error rate: {len(errors)/max(total,1)*100:.1f}%")

    print(f"\n--- Top {top_n} IPs ---")
    for ip, count in ips.most_common(top_n):
        print(f"  {count:>6} | {ip}")

    print(f"\n--- Top {top_n} Paths ---")
    for path, count in paths.most_common(top_n):
        print(f"  {count:>6} | {path[:60]}")

    print(f"\n--- Status Codes ---")
    for status, count in sorted(statuses.items()):
        pct = count / max(total, 1) * 100
        print(f"  {status}: {count:>6} ({pct:.1f}%)")

    print(f"\n--- Methods ---")
    for method, count in methods.most_common():
        print(f"  {method}: {count:,}")

    if errors:
        print(f"\n--- Last 5 Errors ---")
        for e in errors[-5:]:
            print(f"  {e.get('status')} | {e.get('method','')} {e.get('path','')[:50]} | {e.get('ip','')}")


if __name__ == "__main__":
    filepath = sys.argv[1] if len(sys.argv) > 1 else "access.log"
    fmt = "apache"
    top_n = 10

    for i, arg in enumerate(sys.argv):
        if arg == "--format" and i + 1 < len(sys.argv):
            fmt = sys.argv[i + 1]
        if arg == "--top" and i + 1 < len(sys.argv):
            top_n = int(sys.argv[i + 1])

    analyze_logs(filepath, fmt, top_n)
