# decrypt_report.py
import os
from cryptography.fernet import Fernet
import pandas as pd
from io import StringIO

SECRET_KEY = os.getenv("BACKTEST_REPORT_SECRET_KEY", "U3VwZXJTZWNpZXRSYW5kb21DcnlwdG9LZXlNYXRyaXg=")
ENCRYPTED_FILE_PATH = "secure_reports/report_COVID_CRASH_SHOCK.csv.enc"

def unlock_secure_matrix_report():
    print(f"🔓 Decrypting target binary cipher block: {ENCRYPTED_FILE_PATH}")
    if not os.path.exists(ENCRYPTED_FILE_PATH):
        print("❌ Error: Target file path mismatch. Confirm backtester container completed successfully.")
        return

    with open(ENCRYPTED_FILE_PATH, "r") as f:
        ciphertext = f.read()

    try:
        cipher = Fernet(SECRET_KEY.encode())
        plain_bytes = cipher.decrypt(ciphertext.encode())
        plain_text = plain_bytes.decode("utf-8")
        
        print("✅ Decryption successful. Parsing into dataframe analytics...")
        df = pd.read_csv(StringIO(plain_text))
        print("\n", df.to_string(index=False))
    except Exception as e:
        print(f"❌ Verification Failure. Key structural corruption: {e}")

if __name__ == "__main__":
    unlock_secure_matrix_report()
