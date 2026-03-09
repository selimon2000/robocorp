# 🤖 Robocorp Certification Training

A collection of automation bots built as part of the **Robocorp Developer Certification** training program. These robots demonstrate core RPA (Robotic Process Automation) concepts using Python, Playwright, and the Robocorp framework.

---

## 📋 Projects

### Cert 1 — Sales Data Automation (`cert_1.py`)
Logs into the RobotSpareBin Industries intranet, downloads an Excel file, fills in a sales form for each employee, and exports the results as a PDF.

**Highlights:**
- Web login and form automation with Playwright
- Excel file download and parsing
- PDF export of results
- Screenshot capture of the summary page

---

### Cert 2 — Robot Order Automation (`cert_2.py` / shared in document)
Orders robots from RobotSpareBin Industries Inc. by reading order data from a CSV, filling an order form, and saving receipts.

**Highlights:**
- CSV download and table parsing
- Dynamic form filling with error handling (retries on failure)
- Saves each order receipt as a PDF
- Takes a screenshot of each ordered robot and embeds it into the PDF receipt
- Archives all receipts into a ZIP file

---

### Cert 3 — Producer/Consumer Work Items (`cert_3_producer.py` / `cert_3_consumer.py`)
A two-step pipeline that downloads WHO traffic fatality data, filters it, and posts relevant records to a sales system API.

This cert uses the **Producer/Consumer model** — a common RPA pattern where work is split across two separate processes:

- The **Producer** fetches and filters data, then packages each record as a Robocorp Work Item and writes them to a queue.
- The **Consumer** reads from that queue, processes each item independently, and reports success or failure per item.

This separation means the Consumer can be scaled, retried, or swapped out independently of the Producer, and failed items can be retried without re-running the entire pipeline.

> ⚠️ **Order matters:** The Producer must complete before the Consumer is started, as the Consumer reads the work items that the Producer generates.

**Highlights:**
- Producer downloads and filters JSON data, then creates Robocorp Work Items
- Consumer reads each Work Item, validates the country code, and POSTs to an external API
- Handles both business and application-level failures gracefully using Work Item status (`done()` / `fail()`)

#### 🏆 Recommended: Run Cert 3 in Robocorp Control Room

While Cert 3 can be run locally (see below), it is **best run in [Robocorp Control Room](https://cloud.robocorp.com/)**, which has native support for the Producer/Consumer model:

- The Control Room manages the Work Item queue between the Producer and Consumer automatically — no manual file passing required.
- Failed Work Items can be inspected and retried individually from the UI.
- The Producer and Consumer can be configured as a **Process** with linked steps, so they trigger in the correct order automatically.

If you have a Control Room account, upload this repo, create a Process with two steps (Producer → Consumer), and let the platform handle the rest.

---

## ⚡ Performance Optimisations

This project includes several deliberate speed improvements over the standard Robocorp training examples:

- **`uv` for fast dependency management** — Uses [`uv`](https://github.com/astral-sh/uv) instead of `pip`/`conda` for dramatically faster package installs and Python environment setup.
- **Locators outside of loops** — Playwright locators for form fields are created *once* before iterating over data rows, rather than being re-queried on every iteration. This reduces DOM lookup overhead significantly for large datasets.

---

## 🛠️ Prerequisites

1. **Robocorp CLI (`rcc`)** — The only tool you need to install manually. It handles all Python environments and dependencies automatically.

   Download from: [https://github.com/robocorp/rcc/releases](https://github.com/robocorp/rcc/releases)

   Or via terminal:
   ```bash
   # macOS / Linux
   curl -o rcc https://downloads.robocorp.com/rcc/releases/latest/linux64/rcc
   chmod +x rcc && sudo mv rcc /usr/local/bin/

   # Windows (PowerShell)
   Invoke-WebRequest -Uri https://downloads.robocorp.com/rcc/releases/latest/windows64/rcc.exe -OutFile rcc.exe
   ```

2. That's it! `rcc` will set up the rest automatically (including `uv`, Python, and all packages).

---

## 🚀 Running the Bots

This project runs on **Linux, macOS, and Windows**.

Open a terminal in the project root and run any of the following:

```bash
# Cert 1 — Sales Data Automation
rcc run --task "Cert 1"

# Cert 2 — Robot Order Automation
rcc run --task "Cert 2"

# Cert 3 — Producer (generates work items)
rcc run --task "Cert 3 - Produce"

# Cert 3 — Consumer (processes work items)
rcc run --task "Cert 3 - Consume"
```

> **Note for Cert 3:** Run the Producer before the Consumer. The Producer writes work items to `output/work-items-in/work-items.json`, which the Consumer reads.

---

## 📁 Project Structure

```
├── cert_1.py                  # Cert 1 — Sales form automation
├── cert_2.py                  # Cert 2 — Robot order automation
├── cert_3_producer.py         # Cert 3 — Work item producer
├── cert_3_consumer.py         # Cert 3 — Work item consumer
├── robot.yaml                 # Task definitions and environment config
├── devdata/
│   └── work-items-in/         # Sample input work items for local dev
└── output/                    # Generated PDFs, screenshots, ZIPs, work items
```

---

## 📚 Resources

- [Robocorp Documentation](https://robocorp.com/docs)
- [RPA Framework Docs](https://rpaframework.org/)
- [uv — Fast Python Package Manager](https://github.com/astral-sh/uv)
- [Playwright for Python](https://playwright.dev/python/)
