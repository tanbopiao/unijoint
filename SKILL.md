---
name: unijoint
description: 万能契约协议：把任意仓库收编为经过验证的模块——版本钉死、验证门（自带测试＋冒烟探针）、指纹防篡改、受限执行。
---

# 獬豸 · 万能契约协议

当需要让 AI 助手调用外部仓库代码，并要求「先验证、后调用、可追溯」时使用。任意仓库三步收编为模块：收编落位、过验证门、受限调用。

## 用法

```bash
# 安装（PyPI 上架前从源码安装）
pip install git+https://github.com/tanbopiao/unijoint.git#subdirectory=cli

# 收编一个仓库（本地路径或 GitHub 地址均可）
unijoint adopt <repo-path-or-url>

# 过验证门（仓库自带测试全量＋冒烟探针，通过后指纹留档）
unijoint verify <module>

# 受限调用（时限 5s / 内存 256MB / 默认禁网，只放行结构化结果）
unijoint run <module> "print(6*7)"
```

模块调用契约见 `adapters/<module>/module.yaml`；已入列模块清单见 `registry/modules.json`。架构逻辑见 ARCHITECTURE.md，路线图见 ROADMAP.md。

## 输出说明

- `adopt`：落位信息（入口包、有无测试、钉死提交）；无顶层 Python 包的仓库会被拒收并提示。
- `verify`：双通过记录（测试＋探针）与 16 位树指纹留档；无测试或任一失败即拒收，门不可绕过。
- `run`：模块沙箱返回的结构化结果（ok/exit_code/stdout/stderr/duration_s/reason）；过门后被改动的模块（指纹不符）拒绝执行。
