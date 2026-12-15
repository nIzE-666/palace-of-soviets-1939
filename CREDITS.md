# Credits, Sources & Terms · Авторы, источники и условия

[English README](README.md) · [Русский README](README.ru.md) · [Interactive Atlas ↗](https://nize-666.github.io/palace-of-soviets-1939/) · [Evidence by Page](docs/diameters.md)

## Historical Attribution

Historical architectural proposal (Moscow, 1939): **Boris Iofan, Vladimir Shchuko, and Vladimir Gelfreikh**, with acoustic, lighting, stage-machinery, and structural reports by **G. B. Krasin, A. V. Pekarev, I. V. Ekskuzovich, and A. A. Trukhanov**.

Primary published sources cited in this repository:
- *Архитектура Дворца Советов. Материалы V пленума правления Союза советских архитекторов СССР, 1–4 июля 1939 г.* Moscow: Academy of Architecture of the USSR, 1939 ([Tehne digital reproduction](https://tehne.com/event/arhivsyachina/arhitektura-dvorca-sovetov-1939) · [Wayback Machine mirror](https://web.archive.org/web/*/https://tehne.com/event/arhivsyachina/arhitektura-dvorca-sovetov-1939)).
- A. A. Trukhanov, *"Освещение Дворца Советов СССР и научная база проектирования"*, *Elektrichestvo*, 1939, No. 5, pp. 3–9 ([Booksite PDF](https://www.booksite.ru/elektr/1939/1939_5.pdf#page=7)).
- RGANTD (*Russian State Archive of Scientific and Technical Documentation*), architectural acoustics records, Fond 252, op. 3-1, d. 1, 4, 13 ([archive note](https://rgantd.ru/arh-docs/arkhitektura/iz-istorii-razvitiya-arkhitekturnoy-akustiki/)).

Links and short numerical readings are provided for verification; no archival plates or third-party copyrighted photographs are redistributed.

## Two Editions in This Repository

1. **Palace of Soviets · 1939 Complete Interiors Edition (`v2.0.0`, `interiors/`, Web Atlas, Releases)**
   - Procedural Blender 4.3.2 interior reconstruction of 39 functional zones (`A`–`K`), 31,400 verified Geometry Nodes seats, 103 Cycles/AgX views, 14 mesh-derived vector sections, 10 verified architectural walks, 3 *Three Distances* lighting studies (`2560×1440`), and the standalone offline HTML guide.
   - Every zone carries an explicit four-level confidence ledger (**А** documented · **П** plan/section-derived · **И** modern interpretation · **?** unknown) in [`interiors/docs/Zones.txt`](interiors/docs/Zones.txt).
2. **One Seat in 21,000 (`v1.0.0`, `src/`, `data/`)**
   - Standalone Blender 4.3.2 scale study comparing a single seat against a 21,000-chair counting grid (`210 × 100`), the three conflicting 1939 hall diameters (`120 m`, `140 m`, `~160 m`), and a close-up late-1930s writing desk with 40 geometric Cyrillic typewriter keys.

## Production & Visual Method

All 3D geometry, procedural shaders, Blender Python scripts, rendered views, vector sections, layout books, and editorial graphics were created specifically for this project with AI assistance. No third-party 3D models, scanned photogrammetry, external stock textures, or archival scans are embedded.

Framing for the *Three Distances* lighting studies (`05-Study`) studied the eye-level depth composition of Sharif Shameem's *Sutro Baths* reconstruction as a camera-blocking reference only; no external frames, geometry, or audio are included.

## Typography & Licensing

- Editorial typography and PDF monographs use **[Cormorant Garamond](https://github.com/google/fonts/blob/main/ofl/cormorantgaramond/OFL.txt)** and **[IBM Plex Sans](https://github.com/IBM/plex/blob/master/LICENSE.txt)** under the **[SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/)**. Typewriter key legends in `B2` / `Study C` are modeled directly as 3D mesh geometry.
- **Terms:** No blanket open-source license is granted over the complete models, books, or renders unless explicitly stated otherwise. Linked primary historical sources retain their own terms.
