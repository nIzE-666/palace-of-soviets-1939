<p align="center">
  <a href="https://nize-666.github.io/palace-of-soviets-1939/">
    <img src="images/social-preview.png" alt="Palace of Soviets (Moscow, 1939) — Procedural Blender 4.3 Interior Reconstruction & Digital Atlas" width="100%" />
  </a>
</p>

<h1 align="center">Palace of Soviets · Moscow, 1939</h1>

<p align="center">
  <strong>Procedural Blender 4.3 digital reconstruction of the unbuilt 415 m Palace of Soviets — 39 architectural zones, 31,400 verified seats, 103 Cycles renders, 14 vector sections, an interactive web atlas, and the <em>One Seat in 21,000</em> scale study.</strong>
</p>

<p align="center">
  <a href="https://nize-666.github.io/palace-of-soviets-1939/"><img src="https://img.shields.io/badge/Interactive%20Web%20Atlas-103%20Views%20↗-8a3c24?style=for-the-badge" alt="Interactive Web Atlas" /></a>
  <a href="https://github.com/nIzE-666/palace-of-soviets-1939/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/Download%20Edition-v2.0.0%20Complete-10282b?style=for-the-badge" alt="Download v2.0.0" /></a>
  <a href="README.ru.md"><img src="https://img.shields.io/badge/Язык-Русский-4b6260?style=for-the-badge" alt="Русская версия" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Blender-4.3.2%20Cycles%20%2F%20AgX-c7a775?style=flat-square" alt="Blender 4.3.2" />
  <img src="https://img.shields.io/badge/Procedural%20Python-40%20scripts%20%C2%B7%206%2C747%20LOC-183134?style=flat-square" alt="Procedural Python" />
  <img src="https://img.shields.io/badge/Verified%20Seats-31%2C400%20%C2%B7%200%20faults-183134?style=flat-square" alt="Verified Seats" />
  <img src="https://img.shields.io/badge/Primary%20Sources-1939%20V%20Plenum-8a3c24?style=flat-square" alt="1939 V Plenum" />
</p>

<p align="center">
  <a href="https://nize-666.github.io/palace-of-soviets-1939/">Interactive Atlas</a> ·
  <a href="#monumental-interiors-v200">Interiors Gallery</a> ·
  <a href="#three-distances--lighting-studies">Lighting Studies</a> ·
  <a href="#vector-sections--automated-qa">Sections &amp; QA</a> ·
  <a href="#companion-study-one-seat-in-21000-v100">One in 21,000</a> ·
  <a href="#downloads--quick-start">Downloads</a> ·
  <a href="docs/diameters.md#english">Three Diameters</a>
</p>

---

> **Explore online without downloading 277 MB:** open the **[Interactive 103-View Web Atlas](https://nize-666.github.io/palace-of-soviets-1939/)** right in your browser — browse all 39 zones (`Ctrl + K` search), project any camera onto the floor plan and two architectural sections, toggle the 2,506 removable arena chairs on camera 99, and compare the photographic lighting studies side-by-side with the main model.

---

## Monumental Interiors (`v2.0.0`)

Designed by **Boris Iofan, Vladimir Shchuko, and Vladimir Gelfreikh**, the 1939 Palace of Soviets was planned at **415 meters** total height (including a 100 m crowning monument) on the bank of the Moskva River near the Kremlin. The building was never constructed.

This digital study reconstructs the documented interior programme from the **July 1939 V Plenum proceedings** into a fully procedural, verifiable Blender 4.3.2 model: **39 functional zones (`A`–`K`)**, **8,527 objects**, **31,400 Geometry Nodes seats**, and **103 Cycles/AgX views** — with every zone explicitly tagged by historical confidence (**`А`** documented · **`П`** read from plans/sections · **`И`** modern interpretation · **`?`** unknown).

| [![Great Hall — 21,000 seats beneath the 100 m fluted dome](images/interiors/great-hall-amphitheater.jpg)](images/interiors/great-hall-amphitheater.jpg) | [![Zenith view of the 42 m convertible arena without 2,506 parterre chairs](images/interiors/great-hall-zenith-arena.jpg)](images/interiors/great-hall-zenith-arena.jpg) |
|:---|:---|
| **01 · Great Hall (`A1 / A5`)** — Single continuous amphitheater for **21,000 seats**, 32 ring pylons, red porphyry presidium, and a **100 m** luminous dome. | **99A · Convertible Arena (`A2`)** — Overhead zenith view with **2,506 removable parterre chairs** hidden to expose the Ø42 m mechanical turntable platform. |
| [![Small Hall — 6,000 seats and semicircular overhead light](images/interiors/small-hall.jpg)](images/interiors/small-hall.jpg) | [![Banquet Hall — 122 m × 20 m reception hall for 2,000 guests](images/interiors/banquet-hall.jpg)](images/interiors/banquet-hall.jpg) |
| **28 · Small Hall (`D1–D3`)** — Semicircular **6,000-seat** hall with radial opalescent skylight, balcony tier, and full-width crimson stage curtain. | **45 · Banquet Hall (`F1`, `+40 m`)** — **122 × 20 m** state reception hall for **2,000 guests**, double crystal chandelier colonnade, and adjacent service kitchens. |

---

## Three Distances — Lighting Studies

Architectural proportions become visceral when a frame combines **three visual distances** at human eye level (`1.53–1.63 m`): a tactile foreground edge (brass rail, desktop, or marble pier), architectural staffage figures in the midground, and soaring windows or colonnades in the distance.

| [![Hall of Constitution — grazing afternoon sun across 17 m marble piers](images/interiors/study-b-constitution.jpg)](images/interiors/study-b-constitution.jpg) | [![Secretariat at +108 m — typewriter, banker's lamp, and staff by the windows](images/interiors/study-c-secretariat.jpg)](images/interiors/study-c-secretariat.jpg) |
|:---|:---|
| **Study B · Hall of Constitution (`B1`, `+18 m`)** — 75 × 26 × 17 m main foyer; low grazing sunlight casts window mullions across golden marble piers and polished stone. | **Study C · Secretariat (`J2`, `+108 m`)** — Returning from a 100 m dome to the scale of a hand: Cyrillic typewriter (`ОПИСЬ`), rotary phone, and desk lamp overlooking the hall. |
| [![Small Hall Gallery — foreground brass railing, columns, and curved window arc](images/interiors/study-a-gallery.jpg)](images/interiors/study-a-gallery.jpg) | [![Terrace at +74.6 m overlooking the Moskva River and Moscow Kremlin](images/interiors/terrace-kremlin.jpg)](images/interiors/terrace-kremlin.jpg) |
| **Study A · Small Hall Gallery (`D4`)** — Curved two-tier promenade with foreground handrail parallax and directional window light. | **T1 · Open Terrace (`K2`, `+74.6 m`)** — View from the third tower setback across the Moskva River and Bolshoy Kamenny Bridge toward the Moscow Kremlin. |

---

## Vector Sections & Automated QA

Every drawing and camera coordinate in this edition is **computed directly from evaluated Blender geometry** — not hand-traced illustrations.

<p align="center">
  <a href="images/interiors/longitudinal-section.png">
    <img src="images/interiors/longitudinal-section.png" alt="Longitudinal Vector Section of the 1939 Palace of Soviets from -12.6 m to +108 m" width="100%" />
  </a>
</p>

| [![1:72 acoustic cutaway test model on a laboratory table](images/interiors/acoustic-model.jpg)](images/interiors/acoustic-model.jpg) | Engineering &amp; Verification Ledger (`interiors/reference/*.json`) |
|:---|:---|
| **97 · Underground Acoustic Lab (`H3`, `-10.6 m`)**<br>Inspired by archival RGANTD acoustic experiments (`Ф. 252`), a miniature **1:72 cutaway dome model** sits inside the technical ring beneath the Great Hall arena. | <ul><li><strong>39 architectural zones</strong> (<code>A–K</code>), <strong>8,527 objects</strong>, <strong>160 indexed bays</strong></li><li><strong>31,400 Geometry Nodes seats</strong> across 5 halls (<code>21,000 + 6,000 + 1,200 + 1,200 + 2,000</code>)</li><li><strong>157,000 support probes</strong> + <strong>157,000 clearance probes</strong> — <strong>0 faults</strong> (<a href="interiors/reference/seats.json"><code>seats.json</code></a>)</li><li><strong>91,200 line-of-sight rays</strong> sampled across all 100 cameras (<a href="interiors/reference/sight.json"><code>sight.json</code></a>)</li><li><strong>418 walkway segments</strong> &amp; <strong>10 verified architectural walks</strong> (<code>114.6 m</code> to <code>929.9 m</code>, <code>86,204</code> points)</li><li><strong>14 layered vector SVGs</strong> + <strong>18-plate Sections.pdf</strong> + <strong>48-page Atlas.pdf</strong></li><li><strong>40 procedural Python scripts</strong> (<code>6,747</code> lines) + <strong>210 / 210 SHA-256</strong> verified files</li></ul> |

---

## Companion Study: One Seat in 21,000 (`v1.0.0`)

Before building the full 39-zone interior model, this repository began with a focused standalone scale study (`src/`, `v1.0.0`) asking a simple question: **how far back can you move before a single seat vanishes among 21,000?**

![Left: 415 m height scale compared with a person. Right: imagined view from row 47 of a 6,000-seat hall.](images/scale-and-hall-en.jpg)

| [![One red seat in a field of green chairs](images/jacket-en.jpg)](images/jacket-en.jpg) | [![The rows pull apart into 140 blocks of 150 seats](images/A2.jpg)](images/A2.jpg) |
|:---|:---|
| **A1 · One seat in 21,000** — Counting grid (`210 × 100` seats), not a floor plan. | **A2 · Mid-pullback** — Keep tracking the single red seat (`Row 5, Seat 45`). |

[![All 21,000 seats from above — spot the illuminated dot near the right edge](images/A3.jpg)](images/A3.jpg)

### One Room, Three Diameters (`120 m` vs `140 m` vs `~160 m`)

Three 1939 primary accounts agree on the **21,000-seat** capacity, yet report the Great Hall's diameter differently by tens of meters — **Boris Iofan** writes `120 m` (p. 18), **Vladimir Gelfreikh** reports `140 m` in the same proceedings volume (p. 29), and **A. A. Trukhanov** cites `~160 m` in *Elektrichestvo* No. 5 (1939, leaf 7).

[![Three circles at one linear scale: 120 m, 140 m, and about 160 m](images/diameters.png)](docs/diameters.md#english)

[Read full page-by-page source evidence →](docs/diameters.md#english) · [Machine-readable data (`readings.json`)](data/readings.json)

| [![Writing desk with lamp, telephone, and typewriter](images/B1.jpg)](images/B1.jpg) | [![40 brass-rimmed Cyrillic keys built as pure mesh geometry](images/B2.jpg)](images/B2.jpg) |
|:---|:---|
| **B1 · Writing desk (scale of a hand)** — Late-1930s study props. | **B2 · 40 Cyrillic keys** — Every letter is modeled 3D geometry (no external fonts required). |

---

## Downloads & Quick Start

All large binaries (`.blend`, high-res books, full 277 MB archive, and 1080p exterior flyover film) are hosted in **GitHub Releases** so this repository stays lean and fast to clone.

| Package / Asset | Size | What's Inside | Download |
|:---|---:|:---|:---|
| **Interactive Web Atlas** | Live | All 103 views, 39 zones (`Ctrl+K`), plan/section camera locator &amp; light studies | **[Launch Online ↗](https://nize-666.github.io/palace-of-soviets-1939/)** |
| **`Palace-1939-Interiors-Complete.zip`** | 277 MB | Full offline bundle: `Palace-1939-Interiors.blend` (100 cameras + exterior), `Three-Distances.blend`, 103 JPGs, 14 SVGs, 3 PDF books, 40 scripts, `00-Guide.html` | **[Release v2.0.0](https://github.com/nIzE-666/palace-of-soviets-1939/releases/download/v2.0.0/Palace-1939-Interiors-Complete.zip)** |
| **`Atlas.pdf`** | 54 MB | 48-page illustrated monograph of all 39 zones &amp; historical evidence ledger | **[Download PDF](https://github.com/nIzE-666/palace-of-soviets-1939/releases/download/v2.0.0/Atlas.pdf)** |
| **`Sections.pdf`** | 8.3 MB | 18-plate vector architectural book: 14 plans/sections (`1:750–1:1250`) + 10 walk profiles | **[Download PDF](https://github.com/nIzE-666/palace-of-soviets-1939/releases/download/v2.0.0/Sections.pdf)** |
| **`Study.pdf`** | 4.7 MB | *Three Distances* photographic lighting study comparison spreads | **[Download PDF](https://github.com/nIzE-666/palace-of-soviets-1939/releases/download/v2.0.0/Study.pdf)** |
| **`Palace-of-Soviets-1939-1080p.mp4`** | 84 MB | 72-second, 10-shot 1080p exterior architectural flyover film (24 fps) | **[Download MP4](https://github.com/nIzE-666/palace-of-soviets-1939/releases/download/v2.0.0/Palace-of-Soviets-1939-1080p.mp4)** |
| **`One-in-21000.blend`** | 729 KB | Lightweight standalone Blender 4.3.2 scale study (Scenes `A` &amp; `B`, zero external assets) | **[Release v1.0.0](https://github.com/nIzE-666/palace-of-soviets-1939/releases/download/v1.0.0/One-in-21000.blend)** |

### Open or Rebuild in Blender 4.3.2

- **View the complete interiors:** unzip `Palace-1939-Interiors-Complete.zip`, open `01-Model/Palace-1939-Interiors.blend` in **Blender 4.3.2**, pick any frame `1–100` on the timeline to switch cameras, and press `Numpad 0` (`← / →` steps through views).
- **Rebuild the standalone `One in 21,000` scene from this repo** (zero third-party dependencies):
  ```sh
  blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P src/build.py -- --save out/One-in-21000.blend
  blender -b out/One-in-21000.blend --disable-autoexec --python-exit-code 1 -P src/check.py
  ```
  Full build and verification commands: [`docs/build.md`](docs/build.md) · Interiors rebuild manual: [`interiors/docs/Quickstart-EN.txt`](interiors/docs/Quickstart-EN.txt) / [`interiors/docs/README-RU.txt`](interiors/docs/README-RU.txt).

---

## Repository Layout

```text
palace-of-soviets-1939/
├── README.md / README.ru.md   # Bilingual showcase & documentation
├── docs/                      # Primary source diameter audit & Blender build guide
├── data/                      # Structured historical readings & v1.0.0 SHA-256
├── src/                       # Standalone "One in 21,000" Blender generator & QA check
├── interiors/                 # Complete Interiors Edition source code & verification
│   ├── scripts/               # 40 procedural Blender Python modules (6,747 lines)
│   ├── study/                 # Three Distances lighting & compositor scripts
│   ├── reference/             # Automated QA manifests (seats, sight, routes, tours)
│   ├── docs/                  # 39-zone ledger, primary sources, 100 views & 10 walks
│   ├── rebuild.py             # End-to-end deterministic rebuild & QA runner
│   └── check_files.py         # SHA-256 integrity verifier (210 files)
└── images/                    # Curated showcase renders, section plate & social cover
```

---

## Historical Boundaries & Credits

This is an **AI-assisted digital architectural study of an unbuilt 1939 proposal**, not a measured historical survey, structural calculation, egress certification, or official archival blueprint set. Every zone explicitly separates documented 1939 statements (`А`), plan/section derivations (`П`), modern spatial interpretations (`И`), and undocumented gaps (`?`).

[Full Credits, Primary Sources & Terms →](CREDITS.md) · [Evidence by Page →](docs/diameters.md#english) · [39-Zone Ledger →](interiors/docs/Zones.txt)
