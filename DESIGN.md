# RiR website design

This document records the implemented visual system for `docs/`, following the user's request to remove the generic generated-site appearance. It preserves the approved Rewrite Gear identity and the light promotion direction.

## Purpose and composition

The landing page introduces an agent skill, shows its real launch film, explains its four phases and CLI helper, and gives developers an installation path. It must not imply a standalone rewrite engine, measured speed gains, or official endorsement.

The opening uses a large, two-line statement beside a concise explanation and primary installation action. The existing film is the main visual artifact. Workflow and verification use open rows instead of nested cards. Installation owns the single saturated blue region. FAQ and legal links remain secondary.

## Tokens

| Token | Value | Role |
| --- | --- | --- |
| `--paper` | `#F9FAFD` | Page ground and video backing. |
| `--ink` | `#14233E` | Main copy, logo, primary action. |
| `--muted` | `#56657B` | Secondary copy on the light ground. |
| `--blue` | `#2464E8` | Brand emphasis and focus. |
| `--blue-field` | `#215BD7` | Installation region, with white/pale-blue copy. |
| `--line` | `#D3DCE9` | Structural dividers. |
| `--pale` | `#E8EDFB` | Media fallback ground. |
| `--white` | `#FFFFFF` | Inverse text. |

## Typography

Mona Sans is self-hosted as one variable WOFF2 with optical size and weight axes. The logo wordmark remains its original vector outlines. Display type caps at 96 px with proportional tracking no tighter than -0.038em. Ordinary prose is 16 px with 1.65–1.75 line height; captions and metadata are 13–14 px. Code uses the platform monospace stack only where it communicates commands, paths, or data fields.

Heading roles differ: the large hero owns the blue second line; section headings use direct language without decorative eyebrows. Explicit line breaks carry spaces so narrow layouts preserve readable words when the break is suppressed.

## Layout and components

- Maximum content width: 1248 px. Gutters: 48 px wide screens, 32 px intermediate, 20 px narrow.
- Hero: asymmetric columns on desktop, stacked content below 800 px, one text column below 520 px.
- Sections: approximately 96 px of vertical separation on desktop, 52–64 px on smaller screens.
- Numbered workflow rows represent a real sequence. Verification uses a definition list with visible comparison fields.
- Controls use a modest 4 px radius; there are no decorative card shells, grid overlays, shadows, or repeated icon tiles.
- All UI icons are consistent, authored stroke SVGs. Disclosure plus/minus marks use CSS lines. The approved logo is unchanged.
- Agent paths become stacked rows on phones. Long commands wrap safely and retain a copy action.

## Behavior and accessibility

Keep semantic headings, visible focus, the skip link, clipboard fallback, native video controls, captions, transcript, download link, and music attribution. Playback is user-initiated with `preload="none"`; never autoplay the soundtrack. The primary action has one short arrow interaction; reduced motion removes it and smooth scrolling. Do not scatter entrance effects or hide default content behind animation.

## Assets and provenance

The Rewrite Gear assets predate this pass. Video, poster, captions, and music attribution are preserved from the promotion integration at commit `7db97a9`. Mona Sans comes from GitHub's official font repository with its OFL license under `docs/assets/fonts/`. This pass creates no synthetic screenshots, customer evidence, or raster illustrations.

## Design tooling

Impeccable 4.13.1 was manually downloaded from the official `pbakaus/impeccable` repository at `ea6c368455ab63a77ae59aabe933fa560691c019` into the ignored `.design-tools/impeccable/` directory. Its distill, typeset, polish, and craft-floor references informed this work. The native engine download was blocked; no detector or hook pass is claimed. Project telemetry is disabled. See the local `.design-tools/INSTALLATION.md` for the manual-install scope and host-discovery limitation.
