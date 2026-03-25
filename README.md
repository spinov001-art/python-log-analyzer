# 📊 Python Log Analyzer

Parse, filter, and summarize log files in seconds. Supports Apache, Nginx, and JSON formats.

**Zero dependencies — pure Python stdlib.**

## Quick Start

```bash
python log_analyzer.py access.log
python log_analyzer.py --format nginx --top 20 access.log
```

## Features

- Apache/Nginx/JSON log parsing
- Top IPs, paths, status codes, methods
- Error rate calculation
- Data transfer summary
- Zero external dependencies

## Output Example

```
==================================================
LOG ANALYSIS: access.log
==================================================

Total requests: 45,231
Total data transferred: 892.3 MB
Unique IPs: 3,421
Error rate: 2.3%

--- Top 10 IPs ---
   1,234 | 192.168.1.100
     892 | 10.0.0.1

--- Status Codes ---
  200: 42,103 (93.1%)
  301:  1,023 (2.3%)
  404:    892 (2.0%)
  500:    123 (0.3%)
```

## Formats

| Format | Flag | Description |
|--------|------|-------------|
| Apache | `--format apache` | Common/combined log format (default) |
| Nginx | `--format nginx` | Nginx access log |
| JSON | `--format json` | JSON-structured logs |

## Related

- [python-web-monitor](https://github.com/spinov001-art/python-web-monitor) — Track website changes
- [awesome-python-automation-2026](https://github.com/spinov001-art/awesome-python-automation-2026) — Automation tools

## License

MIT
