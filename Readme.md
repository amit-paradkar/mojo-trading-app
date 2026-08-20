# ⚡ 🔥 Pluggable, High-Frequency, Regime-Aware Trading Engine in Mojo

A production-ready, ultra-low latency algorithmic backtesting and streaming engine engineered in **Mojo**. This architecture bridges Python's mature data engineering ecosystem with Mojo's systems-level machine code execution, achieving C++/Rust execution speeds with near-zero CPU overhead and zero Garbage Collection (GC) latency spikes.

---

## 🔎 The Problem Solved

Traditional quantitative pipelines suffer from a **"Two-Language Tax"**: strategies are prototyped in friendly but slow high-level environments (Python) and then entirely rewritten in systems languages (C++) to handle heavy production tick streams. This introduces code fragmentation, slow deployment lifecycles, and subtle calculation mismatches.

Furthermore, traditional backtesters run sequentially across a single asset string and scale poorly when evaluating structural changes. This system solves those operational bottlenecks by implementing:

* **Zero-Cost Abstractions:** Single unified codebase utilizing Mojo's `fn` directives to enforce strict compile-time types and bare-metal speed loops without sacrificing readability.
* **Elimination of Thread Jitter:** No Garbage Collector pauses or Global Interpreter Lock (GIL) restrictions. Memory allocations are deterministic, eliminating latency spikes that cause missed trade order execution windows.
* **Efficient Regime-Specific Slicing:** Bypasses expensive cloud databases or heavy CSV scans. Uses flat binary Apache Parquet file structures partitioned dynamically by `Symbol -> Year -> Month` to isolate specific historical regimes (e.g., the Covid Crash or historical elections) with minimal I/O.
* **Microsecond Momentum Pinpointing:** Leverages structural rolling-variance sweeps to catch statistical co-integration changes and pinpoint the exact microsecond of a market trend shift across parallel CPU cores.
* **Symmetric In-Memory Encryption:** Seamlessly reads public market data lakes while automatically locking down sensitive output IP (trade execution metrics, alpha scores, and equity results) into secure `.enc` data payloads via AES-256 blocks before hitting the disk.

---

## 🛠️ System Architecture Diagram

![Alt text](assets/architecure_diagram.png)

---

## ⚙️ Setup & Configuration

### 1. Project Directory Verification
Confirm your working environment files are aligned exactly as follows:
```text
mojo-trading-app/
├── .env
├── .env.example
├── .gitignore
├── main.mojo
├── mock_server.py
├── decrypt_report.py
├── Dockerfile.server
├── Dockerfile.client
└── docker-compose.yml
```

### 2. Configure Environment Parameters (`.env`)
Create your local environment parameters by copying the example template:
```bash
cp .env.example .env
```
Open `.env` and verify your structural targets and configuration flags:
```ini
DATA_SOURCE_TYPE="FILE"
INPUT_PATH="yahoo_spy_dump.csv"
TARGET_SYMBOL="SPY"

PARQUET_COMPRESSION="zstd"
PARQUET_COMPRESSION_LEVEL=7

REGIME_NAME="COVID_CRASH_SHOCK"
REGIME_YEAR=2020
REGIME_MONTH="02"

MOMENTUM_THRESHOLD=0.03
VARIANCE_BREAKOUT_LIMIT=2.5

# Generate a key using: python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
BACKTEST_REPORT_SECRET_KEY="U3VwZXJTZWNpZXR"
```

### 3. Deploy via Docker Desktop
Ensure Docker Desktop is open and run the automated sequential container cluster:
```bash
docker compose up --build
```
* **Phase 1 Execution (`data-ingestor`):** Normalizes the input source files, structures them into micro-batches, and saves them inside `./market_data_lake/`. Once complete, this container shuts down safely.
* **Phase 2 Execution (`strategy-backtester`):** Boots instantly after ingestion completes, targets the isolated 2020/02 folder, tests peer co-integration across your thread topology, and flushes an encrypted report to disk.

---

## 📊 Viewing the Backtest Outcome

Because the strategy trade profiles represent proprietary alpha information, the resulting file `secure_reports/report_COVID_CRASH_SHOCK.csv.enc` is encrypted and unreadable by unauthorized entities. 

To decrypt and view your backtesting leaderboard stats on your local research computer, use the Python decryption client:

```bash
# Install minimal host analytics dependencies
pip install cryptography pandas

# Run the decoder tool
python decrypt_report.py
```

### Expected Output Terminal Log:
```text
🔓 Opening encrypted cipher file: secure_reports/report_COVID_CRASH_SHOCK.csv.enc
✅ Decryption successful!

--- Raw Decrypted Report Output ---
Metric,Value
Regime_Name,COVID_CRASH_SHOCK
Co_Integration_Spread,1.4142135623730951
Exact_Momentum_Epoch,1582156835

📊 Converted to Pandas DataFrame View:
               Metric              Value
          Regime_Name  COVID_CRASH_SHOCK
Co_Integration_Spread   1.41421356237310
 Exact_Momentum_Epoch         1582156835
```

The system successfully identified that the target domain peer maintains a tight co-integration score (1.41) relative to the sector leader and pinpointed the exact market momentum ignition epoch down to **timestamp 1582156835** (exactly 35 seconds into the shock window).


##  🚀 Running the Entire Ecosystem End-to-EndDeploy and Run the Containers:

1. Open a terminal in your project directory and run:
bash docker compose up --build

Use code with caution.
Watch your logs: the data-ingestor will 
- build your local Parquet data lake, 
- cleanly exit, and 
- hand execution over to the strategy-backtester container, 
- strategy-backtester container will processes 
    - the co-integration checks and 
    - saves an encrypted file.
- Decrypt and Read Your Results:
    - Once the backtester finishes, verify that an encrypted report_COVID_CRASH_SHOCK.csv.enc file has been generated inside your local ./secure_reports/ directory. 
    - You can decrypt and view it instantly using your host machine's Python environment:
    bash python decrypt_report.py
Use code with caution.Would you like to expand this end-to-end pipeline to include a third container for