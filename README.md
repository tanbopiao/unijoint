# 獬豸 · unijoint（万能契约协议）

[中文](README.md) | English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
<p align="center">
  <img src="mascot/readme-hero.png" alt="獬豸 · unijoint 吉祥物" width="640">
</p>

万能契约协议（unijoint）开源发布线的官方仓库。命令行工具已入库，正式规范将陆续入库。

## 快速开始

把任意 GitHub 仓库收编为经过验证的模块，三步过门：

```bash
# 1. 安装（PyPI 上架前从源码安装）
pip install git+https://github.com/tanbopiao/unijoint.git#subdirectory=cli

# 2. 收编一个仓库（本地路径或 GitHub 地址均可）
unijoint adopt https://github.com/tanbopiao/wengcheng-sandbox

# 3. 过验证门（测试＋冒烟探针，通过后指纹留档）
unijoint verify wengcheng-sandbox

# 4. 受限调用（时限/内存限额＋默认禁网，只放行结构化结果）
unijoint run wengcheng-sandbox "print(6*7)"
```

## 吉祥物：獬豸

项目吉祥物为一只软萌黏土风的小獬豸——红棕陶土色身体、奶油色肚皮、额头一只铜金色独角，寓意「明辨曲直、守约而立」。

本目录归档 2026-12-06 锁定的定妆基准与首批图生图衍生稿：

| 文件 | 说明 |
| --- | --- |
| `mascot/baseline-clay-final.png` | 定妆基准图（软萌黏土风，坐姿微笑） |
| `mascot/clay-i2i-derivative-1.png` | 衍生稿一：站立挥手正面 |
| `mascot/clay-i2i-wave-final.png` | 衍生稿二：木栅栏后挥手 |
| `mascot/clay-i2i-guard-final.png` | 衍生稿三：木栅栏后举手守门 |
| `mascot/clay-stickers-i2i-final.png` | 衍生稿四：表情包九宫格（九种表情） |
| `mascot/readme-hero.png` | README 头图（科技场景版） |
| `mascot/readme-hero-alt.png` | 头图备选（暗色场景版） |

所有图像均为 AI 生成素材，以基准图为关键帧经图生图（Qwen-Image-Edit）演化，形象一致性经人工目检确认。

## 模块库

首批三个试点模块已按适配器工厂流程（起草→沙箱试跑→人工把关→入列）登记，版本钉死，许可证逐仓核对：

| 模块 | 类型 | 来源仓库 | 钉死提交 | 许可证 |
| --- | --- | --- | --- | --- |
| awesome-agent-memory | 知识型 | Awesome-Agent-Memory | `d6ba0a23a4e6` | Apache-2.0 |
| kunlun-3d-glb | 数据型 | kunlun-3d-glb | `92d52ca6f9c5` | MIT |
| wengcheng-sandbox | 工具型 | wengcheng-sandbox | `c0ff5ee49fc1` | MIT |

机器可读清单见 [`registry/modules.json`](registry/modules.json)；每个模块的调用契约与验证门记录在对应适配器文件中。

## 说明

- 形象基准一经锁定，后续衍生只变化姿势、表情、场景与构图，不改动体型比例、配色、五官与独角形状。
- 本仓库内容以仓库内文件为准；正式代码与规范将陆续入库。

## 联系与售后

问题反馈与售后联系邮箱：195162494@qq.com

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is unijoint?**
獬豸 · unijoint（万能契约协议） (unijoint) — 万能契约协议（unijoint）开源发布线的官方仓库。命令行工具已入库，正式规范将陆续入库。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install git+https://github.com/tanbopiao/unijoint.git#subdirectory=cli
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
