"""unijoint - turn any repo into a verified module for your AI assistant.

Four shell actions: discover / describe / call / verify.
Tutorial flow: adopt -> verify (pass the gate) -> run.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get("UNIJOINT_HOME", Path.home() / ".unijoint"))
MODULES = HOME / "modules"
GATE = HOME / "gate"
POLICY = {"timeout_s": 5, "memory_mb": 256, "output_cap": 100_000, "allow_network": False}


def _fail(msg: str) -> "NoReturn":  # type: ignore[name-defined]
    print(f"error: {msg}")
    sys.exit(1)


def _tree_fingerprint(root: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(root.rglob("*")):
        if p.is_file() and ".git" not in p.parts:
            h.update(str(p.relative_to(root)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def _git(args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=60)


def cmd_adopt(args):
    src = args[0] if args else _fail("usage: unijoint adopt <repo-path-or-url>")
    if src.startswith(("http://", "https://")):
        name = src.rstrip("/").split("/")[-1].removesuffix(".git")
        dest = MODULES / name
        if dest.exists():
            _fail(f"module already adopted: {name} (delete {dest} to re-adopt)")
        MODULES.mkdir(parents=True, exist_ok=True)
        r = _git(["clone", "--depth", "1", src, str(dest)])
        if r.returncode != 0:
            _fail(f"git clone failed: {r.stderr.strip()[:200]}")
    else:
        path = Path(src).resolve()
        if not path.is_dir():
            _fail(f"not a directory: {path}")
        name = path.name
        dest = MODULES / name
        if dest.exists():
            _fail(f"module already adopted: {name}")
        MODULES.mkdir(parents=True, exist_ok=True)
        shutil.copytree(path, dest, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))

    # describe: scan the repo for a minimal capability stub
    pkg = next((d for d in sorted(dest.iterdir()) if d.is_dir() and (d / "__init__.py").exists()), None)
    tests = dest / "tests"
    has_tests = tests.is_dir() and any(tests.glob("test_*.py"))
    if pkg is None:
        _fail(f"no python package found in {name}; cannot describe entry")
    rev = _git(["rev-parse", "HEAD"], cwd=dest)
    pinned = rev.stdout.strip() if rev.returncode == 0 else _tree_fingerprint(dest)
    meta = {
        "module": name,
        "type": "tool",
        "entry_package": pkg.name,
        "has_tests": has_tests,
        "pinned": pinned,
        "adopted_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "source": src,
    }
    (dest / "unijoint.yaml").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    print(f"adopted: {name}")
    print(f"  entry: {pkg.name}")
    print(f"  tests: {'found' if has_tests else 'none (gate will refuse verify)'}")
    print(f"  pinned: {pinned}")
    print(f"next: unijoint verify {name}")


def cmd_verify(args):
    name = args[0] if args else _fail("usage: unijoint verify <module>")
    dest = MODULES / name
    if not dest.is_dir():
        _fail(f"module not adopted: {name}")
    meta = json.loads((dest / "unijoint.yaml").read_text())
    if not meta.get("has_tests"):
        _fail(f"{name}: no tests found; the gate refuses to pass without the repo's own tests")

    print(f"verifying {name} (pinned {meta['pinned'][:12]}) ...")
    r = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-q", "--no-header", "-x"],
        cwd=dest, capture_output=True, text=True, timeout=180,
    )
    tail = (r.stdout + r.stderr).strip().splitlines()
    tail = "\n".join(tail[-3:])
    if r.returncode != 0:
        print(tail)
        _fail(f"{name}: repo tests failed - gate refused")
    print(f"  repo tests: {tail.splitlines()[-1] if tail else 'ok'}")

    # smoke probe: run a hello snippet through the module's own sandbox runner
    probe = subprocess.run(
        [sys.executable, "-c",
         f"import sys; sys.path.insert(0, {str(dest)!r}); "
         f"from {meta['entry_package']}.sandbox import run_snippet, SandboxPolicy; "
         f"r = run_snippet(\"print('unijoint-probe-ok')\", SandboxPolicy(timeout_s=5, memory_mb=256, output_cap=10000, allow_network=False)); "
         f"sys.exit(0 if r.ok and 'unijoint-probe-ok' in r.stdout else 1)"],
        capture_output=True, text=True, timeout=30,
    )
    if probe.returncode != 0:
        print(probe.stderr.strip()[-300:])
        _fail(f"{name}: smoke probe failed - gate refused")

    fingerprint = _tree_fingerprint(dest)
    record = {"module": name, "pinned": meta["pinned"], "fingerprint": fingerprint,
              "tests": "pass", "probe": "pass", "verified_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    GATE.mkdir(parents=True, exist_ok=True)
    (GATE / f"{name}.json").write_text(json.dumps(record, ensure_ascii=False, indent=2))
    print(f"  smoke probe: pass")
    print(f"passed the gate: fingerprint {fingerprint} recorded")
    print(f"next: unijoint run {name} \"print('hello')\"")


def cmd_run(args):
    if len(args) < 2:
        _fail('usage: unijoint run <module> "<python-code>"')
    name, code = args[0], args[1]
    dest = MODULES / name
    if not dest.is_dir():
        _fail(f"module not adopted: {name}")
    gate = GATE / f"{name}.json"
    if not gate.exists():
        _fail(f"{name} has not passed the gate yet - run: unijoint verify {name}")
    record = json.loads(gate.read_text())
    if _tree_fingerprint(dest) != record["fingerprint"]:
        _fail(f"{name} changed since verification - re-run: unijoint verify {name}")
    meta = json.loads((dest / "unijoint.yaml").read_text())
    probe = subprocess.run(
        [sys.executable, "-c",
         f"import sys, json; sys.path.insert(0, {str(dest)!r}); "
         f"from {meta['entry_package']}.sandbox import run_snippet, SandboxPolicy; "
         f"r = run_snippet({code!r}, SandboxPolicy(timeout_s={POLICY['timeout_s']}, memory_mb={POLICY['memory_mb']}, "
         f"output_cap={POLICY['output_cap']}, allow_network={POLICY['allow_network']})); "
         f"print(json.dumps(r.to_dict(), ensure_ascii=False))"],
        capture_output=True, text=True, timeout=POLICY["timeout_s"] + 15,
    )
    if probe.returncode != 0:
        _fail(f"runner error: {probe.stderr.strip()[-300:]}")
    print(probe.stdout.strip())


def main():
    cmds = {"adopt": cmd_adopt, "verify": cmd_verify, "run": cmd_run}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print("unijoint - turn any repo into a verified module")
        print("usage: unijoint <adopt|verify|run> ...")
        sys.exit(0 if len(sys.argv) >= 2 else 1)
    cmds[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
