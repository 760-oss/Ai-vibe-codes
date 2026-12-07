#!/usr/bin/env python3
"""
AI Workflow & System Diagnostics CLI
A zero-dependency terminal utility for monitoring local resources,
automating workspace setup, and generating structured project snapshots.
"""

import os
import sys
import json
import time
import shutil
import platform
import subprocess
from datetime import datetime
from pathlib import Path


class Style:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"


def banner():
    print(f"{Style.CYAN}{Style.BOLD}")
    print("  ╔══════════════════════════════════════════════════╗")
    print("  ║       AI WORKFLOW & SYSTEM DIAGNOSTICS CLI       ║")
    print("  ╚══════════════════════════════════════════════════╝")
    print(f"{Style.RESET}")


def get_system_metrics() -> dict:
    total, used, free = shutil.disk_usage("/")
    load_avg = os.getloadavg() if hasattr(os, "getloadavg") else (0.0, 0.0, 0.0)
    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "os": f"{platform.system()} {platform.release()}",
        
