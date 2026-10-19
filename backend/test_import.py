#!/usr/bin/env python3
import sys
import traceback

try:
    from app.main import app
    print("[OK] Import successful")
except Exception as e:
    print(f"[ERROR] Import failed: {e}")
    traceback.print_exc()
    sys.exit(1)
