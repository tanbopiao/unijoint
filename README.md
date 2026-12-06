# 獬豸 · unijoint（万能契约协议）

<p align="center">
  <img src="mascot/readme-hero.png" alt="獬豸 · unijoint 吉祥物" width="640">
</p>

万能契约协议（unijoint）开源发布线的官方仓库。当前处于发布前素材归档阶段，正式代码与规范将按发布计划陆续入库。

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
- 本仓库内容以仓库内文件为准；正式发布节奏见项目发布计划。

## 联系与售后

问题反馈与售后联系邮箱：195162494@qq.com
