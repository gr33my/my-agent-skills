import json
import os
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

LEDGER_FILE = "optimization_ledger.json"

def get_ledger_path(workspace_root=None):
    if workspace_root:
        return Path(workspace_root) / LEDGER_FILE
    return Path.cwd() / LEDGER_FILE

def read_ledger(path):
    if not path.exists():
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Error: Ledger at {path} is corrupted.")
        sys.exit(1)

def write_ledger(path, data):
    temp_path = path.with_suffix(".json.tmp")
    try:
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        os.replace(temp_path, path)
    except Exception as e:
        print(f"Error writing ledger atomically: {e}")
        if temp_path.exists():
            temp_path.unlink()
        sys.exit(1)

def init_ledger(path):
    if path.exists():
        print(f"Ledger already exists at {path}")
        return
    data = {
        "task_id": str(uuid.uuid4()),
        "status": "initialized",
        "current_step": 0,
        "history": [
            {"timestamp": datetime.now(timezone.utc).isoformat(), "action": "Protocol Initialized"}
        ],
        "metrics": {}
    }
    write_ledger(path, data)
    print(f"Initialized new observer ledger at {path}")

def update_status(path, status, step_increment, action, metrics=None):
    data = read_ledger(path)
    if not data:
        print("Error: Ledger not found. Run init first.")
        sys.exit(1)
    
    data["status"] = status
    if step_increment:
        data["current_step"] += step_increment
    if metrics:
        data["metrics"].update(metrics)
        
    data["history"].append({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "action": action
    })
    
    write_ledger(path, data)
    print(f"Ledger updated: Status='{status}', Step={data['current_step']}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python state_manager.py [init|read|update] [args]")
        sys.exit(1)
        
    action = sys.argv[1]
    ledger_path = get_ledger_path()
    
    if action == "init":
        init_ledger(ledger_path)
    elif action == "read":
        data = read_ledger(ledger_path)
        if data:
            print(json.dumps(data, indent=4))
        else:
            print("Ledger not found.")
            sys.exit(1)
    elif action == "update":
        if len(sys.argv) < 4:
            print("Usage: python state_manager.py update <status> <action_description> [--step]")
            sys.exit(1)
        status = sys.argv[2]
        action_desc = sys.argv[3]
        step_inc = 1 if len(sys.argv) > 4 and sys.argv[4] == "--step" else 0
        update_status(ledger_path, status, step_inc, action_desc)
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
