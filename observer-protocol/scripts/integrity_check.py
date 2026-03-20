import sys
import json
from pathlib import Path

LEDGER_FILE = "optimization_ledger.json"

def get_ledger_path():
    return Path.cwd() / LEDGER_FILE

def check_integrity():
    ledger_path = get_ledger_path()
    
    print("--- Observer Protocol: Integrity Check ---")
    
    if not ledger_path.exists():
        print(f"[FAIL] Ledger file not found at {ledger_path}")
        print("Please initialize the ledger using state_manager.py init")
        return False
        
    try:
        with open(ledger_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        print(f"[FAIL] Ledger is not valid JSON. Corruption detected.")
        return False
        
    required_keys = ["task_id", "status", "current_step", "history"]
    missing_keys = [k for k in required_keys if k not in data]
    
    if missing_keys:
        print(f"[FAIL] Ledger is missing critical keys: {', '.join(missing_keys)}")
        return False
        
    print(f"[OK] Ledger parsed successfully. Task ID: {data['task_id']}")
    print(f"[OK] Current Status: {data['status']}, Step: {data['current_step']}")
    
    if not isinstance(data.get("history"), list):
        print("[FAIL] History must be a list of events.")
        return False
        
    print(f"[OK] History contains {len(data['history'])} entries.")
    
    # Structural integrity and physical existence confirmed.
    # Future enhancements could include verifying specific physical state 
    # artifacts against the 'metrics' or 'status'.
    
    print("--- Integrity Check Passed ---")
    return True

if __name__ == "__main__":
    if check_integrity():
        sys.exit(0)
    else:
        sys.exit(1)
