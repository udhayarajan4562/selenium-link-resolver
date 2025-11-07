# Selenium Link Resolver

Resolve shortened or redirecting URLs in bulk by driving a headless Chrome session via Selenium. The script ingests URLs from input_links.txt, follows each redirect, and persists the canonical destinations to resolved_links.txt.

## Features
- Headless Chrome automation for fast, windowless execution.
- Graceful error capture so failures are logged alongside successful results.
- Simple file-based workflow suitable for cron jobs or CI pipelines.

## Prerequisites
- Python 3.8+
- Google Chrome installed on the host system
- pip for dependency management

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install selenium webdriver-manager
```

## Usage

1. Populate input_links.txt with one URL per line.
2. Activate the virtual environment (if created).
3. Run the script:

```bash
python resolve_links.py
```

4. Inspect the resolved URLs in resolved_links.txt.

## Project Structure
- resolve_links.py — Headless Selenium automation script.
- input_links.txt — Source list of URLs to resolve.
- resolved_links.txt — Output file containing final destinations.

## Workflow Diagram

![Workflow Diagram](workflow-diagram.png)

## Troubleshooting
- Ensure Chrome is installed and matches the driver version that `webdriver-manager` fetches.
- If running in a restricted environment, add `--disable-dev-shm-usage` to the Chrome options in resolve_links.py.
- Increase the `time.sleep` delay if redirects require additional processing time.

## License
MIT License

Copyright (c) 2025 Selenium Link Resolver Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.