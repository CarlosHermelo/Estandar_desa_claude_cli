#!/usr/bin/env python3
"""
Hook: validate_bash.py
PreToolUse — Bash
Bloquea comandos peligrosos antes de que se ejecuten.
"""
import sys
import json

BLOCKED_PATTERNS = [
    "rm -rf /",
    "rm -rf ~",
    "DROP TABLE",
    "DROP DATABASE",
    "DELETE FROM",
    "truncate",
    "> /dev/sda",
]

def main():
    try:
        data = json.load(sys.stdin)
        command = data.get("tool_input", {}).get("command", "")

        for pattern in BLOCKED_PATTERNS:
            if pattern.lower() in command.lower():
                print(f"[HOOK PreToolUse] BLOQUEADO: comando contiene '{pattern}'", file=sys.stderr)
                sys.exit(1)

        sys.exit(0)
    except Exception as e:
        print(f"[HOOK PreToolUse] Error en validación: {e}", file=sys.stderr)
        sys.exit(0)  # En caso de error del hook, no bloqueamos

if __name__ == "__main__":
    main()
