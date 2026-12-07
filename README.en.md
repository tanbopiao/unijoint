# unijoint (Universal Contract Protocol)

<p align="center">
  <img src="mascot/readme-hero.png" alt="unijoint mascot" width="640">
</p>

[中文](README.md) | English

Official repository of the unijoint (Universal Contract Protocol) open-source release line. The command-line tool is included; the formal specification will be added progressively.

## Quick Start

Turn any GitHub repository into a verified module in three steps:

```bash
# 1. Install (from source until the PyPI release)
pip install git+https://github.com/tanbopiao/unijoint.git#subdirectory=cli

# 2. Adopt a repository (local path or GitHub URL)
unijoint adopt https://github.com/tanbopiao/wengcheng-sandbox

# 3. Pass the verification gate (tests + smoke probes; fingerprint archived on success)
unijoint verify wengcheng-sandbox

# 4. Sandboxed invocation (time/memory limits + network disabled by default; only structured results are returned)
unijoint run wengcheng-sandbox "print(6*7)"
```

## Mascot: Xiezhi

The project mascot is a soft, clay-style little xiezhi — a reddish-brown terracotta body, a cream belly, and a single bronze-gold horn on its forehead, standing for "telling right from wrong and keeping one's word."

This directory archives the character baseline locked on 2026-12-06 and the first batch of image-to-image derivatives:

| File | Description |
| --- | --- |
| `mascot/baseline-clay-final.png` | Character baseline (soft clay style, sitting and smiling) |
| `mascot/clay-i2i-derivative-1.png` | Derivative 1: standing and waving, front view |
| `mascot/clay-i2i-wave-final.png` | Derivative 2: waving behind a wooden fence |
| `mascot/clay-i2i-guard-final.png` | Derivative 3: raising a hand as gatekeeper behind a wooden fence |
| `mascot/clay-stickers-i2i-final.png` | Derivative 4: sticker sheet (nine expressions) |
| `mascot/readme-hero.png` | README hero image (tech-scene version) |
| `mascot/readme-hero-alt.png` | Alternate hero image (dark-scene version) |

All images are AI-generated material, evolved from the baseline image as the key frame via image-to-image generation (Qwen-Image-Edit); character consistency was confirmed by human review.

## Module Registry

The first three pilot modules were registered through the adapter-factory workflow (draft → sandbox trial → human review → enrollment), with pinned versions and per-repository license checks:

| Module | Type | Source repository | Pinned commit | License |
| --- | --- | --- | --- | --- |
| awesome-agent-memory | Knowledge | Awesome-Agent-Memory | `d6ba0a23a4e6` | Apache-2.0 |
| kunlun-3d-glb | Data | kunlun-3d-glb | `92d52ca6f9c5` | MIT |
| wengcheng-sandbox | Tool | wengcheng-sandbox | `c0ff5ee49fc1` | MIT |

See [`registry/modules.json`](registry/modules.json) for the machine-readable manifest; each module's invocation contract and verification-gate records are kept in the corresponding adapter file.

## Notes

- Once the character baseline is locked, derivatives may only vary pose, expression, scene, and composition — body proportions, color scheme, facial features, and the horn shape stay unchanged.
- Files in this repository are authoritative; the formal code and specification will be added progressively.

## Contact and Support

For questions and after-sales support: 195162494@qq.com
