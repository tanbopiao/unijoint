# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 三步过门：adopt 收编 → verify 验证（测试＋冒烟探针，通过后指纹留档） | 功能实测 | unijoint adopt <仓库> 后 unijoint verify <仓库> | 验证通过并留指纹档案 |
| 本地路径与 GitHub 地址均可收编 | 功能实测 | 分别用本地路径与 GitHub 地址跑 adopt | 两种来源均可收编 |

> 定性声称以文档审读与结构核对为准；可跑命令以本机重跑为准。

## 一键复现

```bash
pip install git+https://github.com/tanbopiao/unijoint.git#subdirectory=cli
unijoint verify <已收编仓库>
```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)
