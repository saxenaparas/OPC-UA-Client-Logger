# OPC UA Client Data Logger

> **Data Integration - Assignment 2 Implementation**
>
> An OPC UA client that connects to an OPC UA server simulator, reads 10 dummy tags at regular intervals, and logs the data into hourly CSV files.

---

## 🚀 Project Summary

This project implements a reliable OPC UA client in Python that:
- Connects to an OPC UA server (simulator) using the OPC UA protocol.
- Reads 10 configured tags every minute.
- Writes readings into hourly-rotated CSV files with both human-readable and epoch timestamps.
- Supports environment-based configuration and a node-browsing utility to discover tags.

This repository is designed to fulfil the Data Integration Assignment requirements and to be easy to run, configure, and inspect.

---

## ✨ Features

- Connects to OPC UA servers (supports unsecured and secured endpoints).
- Reads _10 tags_ every `LOG_INTERVAL` seconds (default: 60s).
- Logs data into CSV files named: `OPC_Log_YYYY-MM-DD_HH.csv` (hourly rotation).
- CSV columns include `Timestamp (24hr)`, `Timestamp (epoch)`, and `Tag1`..`Tag10`.
- Automatic file switching on hour changes (continuous run capability).
- `.env`-based configuration with sensible defaults.
- `browse_nodes.py` utility to help discover node identifiers (ns=..., s=..., i=...).

---

## 📁 Repository Structure

```
opc-ua-client-logger/
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules for sensitive files
├── README.md                       # Project documentation (this file)
├── browse_nodes.py                 # Utility to browse server node structure
├── config.py                       # Configuration settings loader
├── main.py                         # Main OPC UA client application
├── requirements.txt                # Python dependencies
└── sample_sheets/                  # Sample hourly output CSVs
    ├── OPC_Log_2025-09-17_22.csv
    └── OPC_Log_2025-09-17_23.csv
```

---

## 🛠️ Prerequisites

- Python 3.8+ (3.10 recommended)
- An OPC UA server (simulator). Popular options used during testing:
  - Integration Objects' OPC UA Server Simulator (used in this assignment)
  - Prosys OPC UA Simulation Server
  - Matrikon OPC UA Simulator

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/opc-ua-client-logger.git
cd opc-ua-client-logger
```

2. (Recommended) create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

3. Install requirements:

```bash
pip install -r requirements.txt
```

4. Copy environment template and configure:

```bash
cp .env.example .env
# Edit .env with your preferred editor
```

---

## ⚙️ Configuration

Open `.env` and update values to match your environment. Example values and explanation:

```env
# OPC UA server endpoint
OPC_SERVER_URL=opc.tcp://localhost:62640/IntegrationObjects/ServerSimulator

# Poll interval in seconds (default: 60)
LOG_INTERVAL=60

# Optional: security/credentials for secured servers
OPC_USERNAME=
OPC_PASSWORD=
OPC_SECURITY_POLICY=

# Optional: comma-separated list of tags to read (node ids)
# Example: ns=2;s=Tag1,ns=2;s=Tag2,ns=2;s=Tag3
OPC_TAGS=

# Output folder (optional). If blank, files are written next to script.
OUTPUT_DIR=
```

### Tag configuration notes
- **Default behaviour:** If `OPC_TAGS` is not set, the client will attempt to read `ns=2;s=Tag1` through `ns=2;s=Tag10` (Integration Objects default from `Realtimedata`).
- **Custom tags:** Provide node identifiers (comma-separated). Accepted formats include `ns=2;s=YourTag`, `ns=3;i=1001`, etc.

---

## 🚀 Usage

1. Start your OPC UA server simulator and ensure it is reachable.

2. (Optional) Run the node-browsing helper to discover nodes and node-ids:

```bash
python browse_nodes.py
```

3. Run the main client:

```bash
python main.py
```

The client will connect, poll configured tags at `LOG_INTERVAL` seconds, and append rows to the current hour CSV. When the hour changes, it will open a new file for the new hour.

---

## 📊 CSV Output Format

- Files follow the naming pattern: `OPC_Log_YYYY-MM-DD_HH.csv`
- CSV header:

```
Timestamp (24hr),Timestamp (epoch),Tag1,Tag2,Tag3,Tag4,Tag5,Tag6,Tag7,Tag8,Tag9,Tag10
```

- Example row:

```
2025-09-17 22:54:49,1758129889,14617,167040122,-262582115312103867,815,1747354319,1308994859966493043,2.4958689483822923e-28,www.integrationobjects.com,228,True
```

**Notes:** Tag values are written as their Python string representations. Numeric values, booleans and strings are written as-is.

---

## 🔧 Implementation Details

- **OPC UA client library:** `opcua` (Python OPC-UA)
- **Data handling & CSV:** `pandas` is used for convenience in creating the DataFrame/CSV output.
- **Configuration loader:** `python-dotenv` to read `.env`.
- **Main loop:** Connect → read tags every `LOG_INTERVAL` seconds → write to CSV (append) → on hour change, create a new file and write header.
- **Robustness:** The client attempts reconnection on network errors and logs exceptions to the console (and optionally to a log file if enabled).

---

## ✅ Assignment Requirements — Mapping

This implementation was designed to satisfy the assignment checklist:
- OPC UA client in Python ✅
- Connects to simulated OPC UA server (Integration Objects) ✅
- Reads 10 dummy tags (Tag1..Tag10 in `Realtimedata`) ✅
- Polls once per minute (configurable) ✅
- Logs to hourly CSV files with naming convention ✅
- Includes both timestamp formats (24‑hr and epoch) ✅
- Continuous run and automatic file switching ✅
- Clear docs, sample outputs, `.env.example`, and `browse_nodes.py` utility ✅

---

## 🧰 Troubleshooting & Tips

- **Cannot connect to server:**
  - Verify `OPC_SERVER_URL` matches the simulator’s endpoint (protocol and port).
  - Make sure firewall rules are not blocking the port.

- **Tags return `BadNodeIdUnknown` or `BadVariableIdUnknown`:**
  - Use `browse_nodes.py` to confirm node ids.
  - Check the server namespace index (`ns`) and the identifier type (`s`=string, `i`=numeric).

- **Values are empty or `None`:**
  - Confirm the simulator is configured to provide the variable values and that the tag is enabled.

- **CSV not rotating at hour boundary:**
  - Confirm system clock/timezone is correct. The script uses the system local time for file naming.

---

## 🧪 Tests & Sample Output

Sample CSV files are provided in `sample_sheets/` for quick validation. You can open them with Excel, LibreOffice, or any text editor.

---

#### 👨‍💻 Developed by **[Paras Saxena](https://saxenaparas.vercel.app/)**
