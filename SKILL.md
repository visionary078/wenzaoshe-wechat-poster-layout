---
name: wenzaoshe-wechat-poster-layout
description: Design and generate Wenzaoshe Lab (问造社Lab) poster-style WeChat Official Account (公众号) HTML layouts with built-in brand logo, QR footer, Ask-8D radar chart, warm grid-paper canvas, navy/cobalt/orange modular cards, dark manifesto banners, 2x2 bento grids, and an interactive preview toolbar for one-click WeChat copy and PDF export. Use whenever the user asks for 问造社公众号排版, 海报风排版, 网格纸卡片排版, 卡片式长图文, WeChat article formatting, or wants to turn copy into Wenzaoshe Lab poster HTML or sliced long-poster PNGs.
---
# Wenzaoshe WeChat Poster Layout

Convert articles, brand narratives, workshop recaps, or educational copy into standalone Wenzaoshe Lab (问造社Lab) poster-style WeChat Official Account HTML layouts, with optional multi-strip PNG poster slicing.

## Bundled Brand Assets

Always reuse the official brand files inside this skill directory instead of inventing placeholder graphics:

- `assets/brand-header-logo.png` - Official horizontal logo (1800x700 RGBA) for the preview-only header card (`data-preview-only="brand-header"`).
- `assets/brand-tail-qrcode.png` - Official closing banner with logo, slogan, and WeChat Official Account QR code (1500x640 RGB) for the preview-only footer card (`data-preview-only="brand-tail"`).
- `assets/ask-8d-radar.svg` - Official Ask-8D 8-dimension competency radar chart SVG for inline embedding whenever an article introduces the Ask-8D observation framework.
- `references/brand-profile.md` - Brand voice, default slogans, color semantics, and Ask-8D labels.
- `references/template-components.html` - WeChat-compatible inline HTML component library, preview toolbar, print CSS, and one-click clipboard sanitizer.
- `scripts/embed_assets.py` - Inlines `assets/brand-header-logo.png` and `assets/brand-tail-qrcode.png` as base64 Data URIs into any generated HTML file so it works as a single portable file.
- `scripts/slice_poster.py` - Slices a rendered long poster PNG cleanly along blank grid-paper gaps without severing card borders or section headings.

## When to Use

- Formatting any Wenzaoshe Lab WeChat Official Account article (品牌叙事, 课程/工坊复盘, 活动招募, 家长指南, 教育观点).
- Converting raw Markdown or plain text copy into a grid-paper modular poster HTML file ready for one-click paste into the WeChat MP editor.
- Exporting long poster PNGs or 3 to 4 vertical poster strips for Moments, Xiaohongshu, or community sharing.

## Design System

Use these tokens by default (details in `references/brand-profile.md`):

- **Outer Preview Stage**: `#e9edf5` with 24px grid lines (`rgba(24,34,61,.05)`).
- **Article Grid-Paper Canvas**: `#fafaf7` with 20px grid lines (`rgba(27,36,59,0.045)`).
- **Text Hierarchy**: Primary `#18223d`, body `#33405c`, secondary `#475569`, monospace eyebrow `#7b88a3`.
- **Dark Surface (Manifesto Banner & Closing Plaque)**: `#19233c` background, `#f4f7fc` body text, `#ff9466` / `#ff7b47` warm orange highlight, `#7dd3fc` sky-blue highlight, `#8295bf` muted monospace label.
- **Cobalt Blue (Primary Accent)**: `#2553d8`; inline pill `#e9f0ff` background with `#1e40af` text.
- **Warm Orange (Attention & CTA)**: `#ea580c`; inline pill `#fff1ea` background with `#c94318` text; callout box `#fff5f0` with `#fed7c3` border and `#7c2d12` text.
- **Growth Green (Positive Outcomes)**: `#16a34a`; inline pill `#e7f7ee` background with `#15803d` text.
- **Card Borders & Chips**: Reading card `1px solid #d7dfec`, structural card `1.5px solid #2b3448`, featured card `1.5px solid #2553d8` with `box-shadow:0 6px 18px rgba(37,83,216,0.10)`, neutral chips `#f1f4f9` / `#475569`.

## Workflow

1. **Load References**: Read `references/brand-profile.md` and `references/template-components.html` before drafting HTML.
2. **Structure the Copy**: Divide source text into an opening (`00`), 3 to 5 numbered sections (`01`..`05`), and the official Wenzaoshe Lab closing plaque + QR footer. Keep paragraphs concise (2 to 4 lines) and apply 1 to 3 inline highlight pills per card.
3. **Assemble Modular Poster Cards**: Alternate card types for visual rhythm:

   - **Opening (`00`)**: Monospace meta bar, two-line `<h1>` (`data-preview-only="title"`), official logo card (`data-preview-only="brand-header"`), cobalt lead callout bar (`#eef3ff`), and opening hook card.
   - **Section Headers (`01`..`0N`)**: Top border `1.5px solid #dbe2ee`, 2-column `<table>` monospace eyebrow, two-line `<h2>` with second line in `#2553d8`.
   - **Body & Frameworks**: Mix standard reading cards, structural cards (`#2b3448`), featured cards (`#2553d8`), 2x2 table Bento grids, warm orange tip boxes, and nested dark numbered checklists (`01 / 02 / 03`).
   - **Dark Manifesto Banners (`#19233c`)**: Use for core brand beliefs, key takeaways, or engineering/AI boundaries. Never place two dark banners consecutively.
   - **Ask-8D Radar Card**: When Ask-8D is mentioned, embed the inline SVG from `assets/ask-8d-radar.svg` inside a structural card with the 4x2 dimension matrix and warm orange legend.
   - **Closing Sign-Off**: Official dark brand plaque (`问造社Lab` / `让好奇心动手。` / `无问不造 · 无造不问`) followed by the preview-only QR banner (`data-preview-only="brand-tail"`).

4. **Inline Brand Assets**: Reference `{{BRAND_HEADER_SRC}}` and `{{BRAND_TAIL_SRC}}` while drafting, then run:

   ```bash
   python scripts/embed_assets.py output.html
   ```

   This embeds both official PNGs as base64 Data URIs so the output HTML is 100% self-contained.

5. **Optional Long-Poster Slicing**: If the user wants sliced PNG strips (e.g. 4 strips for Moments or Xiaohongshu), render the article to a full-height PNG and run:

   ```bash
   python scripts/slice_poster.py full_poster.png --strips 4 --out-dir ./slices
   ```

   Inspect the output strips to confirm every section header (`01 / ...`, `04 / ...`, etc.) stays at the top of the strip where its section begins.

## Verification Checklist

- Every element inside `[data-preview-root="article"]` uses inline `style` attributes and `<table>` alignment (no CSS Flexbox or Grid inside copied article content).
- `h1`, `brand-header`, and `brand-tail` carry `data-preview-only` so the one-click "复制公众号正文" button strips them cleanly for WeChat MP paste while keeping them visible in preview and PDF export.
- Both official brand images (`brand-header-logo.png` and `brand-tail-qrcode.png`) render cleanly when opened offline.
- No extra ASCII spaces appear immediately before or after inline Chinese `<span style="background-color:...;">` pills.
- Sliced poster PNGs break only in blank grid-paper gaps with no cut borders or orphaned section headings.

## Gotchas

- **WeChat MP strips external styles, classes, flexbox, and base64 images**: Keep all styling inline, use `<table>` for multi-column rows, and keep base64 header/footer images marked with `data-preview-only` so editors upload cover/footer images natively in WeChat MP.
- **Keep contrast and pacing balanced**: Break up more than 3 consecutive paragraphs with a Bento grid, dark manifesto banner, or warm orange callout box.
- **Avoid orphaned headings when slicing**: Never split a long poster by naive equal height (`H // 4`). Use `scripts/slice_poster.py` or align cuts to the blank grid rows immediately above each section divider (`#dbe2ee`).
