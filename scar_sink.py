"""scar_sink.py -- all SCAR evidence goes to the hash-chained ledger on disk."""
import threading
from pathlib import Path

from ledger_append import EvidenceLedger

LEDGER_PATH = Path(__file__).resolve().parent / "scar_ledger.jsonl"
_LOCK = threading.Lock()


def emit_scar_event(event_dict):
    with _LOCK:
        return EvidenceLedger(LEDGER_PATH).append(event_dict)
