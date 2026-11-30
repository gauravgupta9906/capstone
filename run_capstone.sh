#!/usr/bin/env bash
# Integrated Bash Orchestrator for OS Resource Management Capstone
# Student: Anuran Saha | Roll No: 2401010095

set -euo pipefail

APP_SCRIPT="os_capstone_sim.py"
LOG_FILE="capstone_activity.log"

echo "============================================================"
echo " [BASH WRAPPER] Starting OS Capstone Environment Check"
echo " Hostname : $(hostname) | Kernel: $(uname -s)"
echo " Timestamp: $(date '+%Y-%m-%d %H:%M:%S')"
echo "============================================================"

if [[ ! -f "$APP_SCRIPT" ]]; then
    echo "[ERROR] $APP_SCRIPT not found in $(pwd)" >&2
    exit 1
fi

# Enforce least-privilege permissions (0750 for script, 0640 for logs)
chmod 750 "$APP_SCRIPT" 2>/dev/null || true

echo "[BASH WRAPPER] Launching Python OS Resource Simulator in --auto benchmark mode..."
python3 "$APP_SCRIPT" --auto || python "$APP_SCRIPT" --auto

if [[ -f "$LOG_FILE" ]]; then
    chmod 640 "$LOG_FILE" 2>/dev/null || true
    echo ""
    echo "[BASH WRAPPER] Audit Log Tail ($LOG_FILE):"
    tail -n 6 "$LOG_FILE"
fi

echo "[BASH WRAPPER] Execution completed cleanly."