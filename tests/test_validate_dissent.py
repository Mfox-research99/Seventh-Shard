"""The shipped example dissent must pass the CI validator against its shipped log.

Regression: the validator searched the raw JSON text of the log, where line breaks
and quotes are escaped, so any multi-line dissent failed the verbatim check.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _run(tmp_path, record_src):
    commons = tmp_path / "commons"
    commons.mkdir()
    shutil.copy(record_src, commons / "record.json")
    return subprocess.run(
        [sys.executable, str(ROOT / "utils" / "validate_dissent.py"),
         "--commons-dir", str(commons),
         "--logs-dir", str(ROOT / "dissents" / "logs"),
         "--schema", str(ROOT / "dissents" / "schema.json")],
        capture_output=True, text=True)


def test_example_record_validates(tmp_path):
    r = _run(tmp_path, ROOT / "dissents" / "examples" / "dissent_example.json")
    assert r.returncode == 0, r.stdout + r.stderr


def test_altered_dissent_text_is_rejected(tmp_path):
    import json
    rec = json.loads((ROOT / "dissents" / "examples" / "dissent_example.json").read_text())
    rec["dissent"]["text"] += " This sentence was never said by the model."
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(rec))
    r = _run(tmp_path, bad)
    assert r.returncode != 0 and "not found verbatim" in r.stdout


def test_ci_command_passes_on_shipped_tree():
    r = subprocess.run(
        [sys.executable, "utils/validate_dissent.py", "--commons-dir", "dissents/commons",
         "--logs-dir", "dissents/logs", "--schema", "dissents/schema.json"],
        cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
