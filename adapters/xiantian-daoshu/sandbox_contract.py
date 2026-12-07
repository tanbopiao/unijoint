# -*- coding: utf-8 -*-
"""unijoint 受限执行契约接口（适配器工厂起草 2026-12-07）。

契约：run_snippet(code, policy) → RunResult(ok, stdout, stderr, timed_out)
策略：时限 / 内存限额 / 输出上限；默认禁网（本适配器不提供任何网络能力，
网络隔离由外层运行环境保证）。只放行结构化结果。
"""
import resource
import subprocess
import sys

_ALLOWED_ENV = {"PATH": "/usr/bin:/bin", "HOME": "/tmp", "LANG": "C.UTF-8"}


class SandboxPolicy:
    def __init__(self, timeout_s=5, memory_mb=256, output_cap=10000, allow_network=False):
        self.timeout_s = timeout_s
        self.memory_mb = memory_mb
        self.output_cap = output_cap
        self.allow_network = allow_network


class RunResult:
    def __init__(self, ok, stdout="", stderr="", timed_out=False):
        self.ok = ok
        self.stdout = stdout
        self.stderr = stderr
        self.timed_out = timed_out

    def to_dict(self):
        return {"ok": self.ok, "stdout": self.stdout,
                "stderr": self.stderr, "timed_out": self.timed_out}


def run_snippet(code, policy=None):
    policy = policy or SandboxPolicy()
    lim = policy.memory_mb * 1024 * 1024
    prelude = (
        "import resource,sys\n"
        "resource.setrlimit(resource.RLIMIT_AS, (%d, %d))\n"
        "sys.argv=['snippet']\n" % (lim, lim)
    )
    try:
        p = subprocess.run(
            [sys.executable, "-c", prelude + code],
            capture_output=True, text=True,
            timeout=policy.timeout_s, env=dict(_ALLOWED_ENV),
        )
        return RunResult(
            p.returncode == 0,
            (p.stdout or "")[: policy.output_cap],
            (p.stderr or "")[: policy.output_cap],
        )
    except subprocess.TimeoutExpired:
        return RunResult(False, "", "timeout: exceeded %ss" % policy.timeout_s, timed_out=True)
    except Exception as e:  # noqa: BLE001 — 契约要求只放行结构化结果
        return RunResult(False, "", "runner error: %s" % e)
