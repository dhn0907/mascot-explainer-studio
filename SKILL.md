---
name: mascot-explainer-studio
description: Produce broadcast-ready 9:16 Vietnamese mascot explainer videos (TikTok / Facebook Reels / YouTube Shorts) with hand-drawn mascot lip-sync via Rhubarb Lip Sync, staggered 3-tier cards, 20% steady warm BGM, and automated 9-frame + 1:1 close-up QA.
---

# Mascot Explainer Studio Skill

Use this skill whenever the user asks to create a new short-form vertical explainer video in the **Mascot Explainer (3-Tier Cream Grid + Hand-Drawn Talking Mascot)** format, or to swap in a new mascot.

## Workflow
1. Read `AGENTS.md` and `docs/PRODUCTION_RULES.md`.
2. Ask the user for the **final goal** and **topic** if not yet provided.
3. **Script Tournament (Khâu 2):** Draft 3 distinct spoken Vietnamese angles (`145–185 words`, ~`45–55s`), lint all 3 with `python scripts/script_lint.py <draft.txt>`, pick the highest-scoring champion (`>= 85/100`, zero AI cliches), and confirm with the user.
4. **Assets & `episode.json` (Khâu 3):**
   - Gather/generate 100% literal, 0%-human, 0%-English-text visuals for every scene into `remotion-app/public/episodes/<episode_id>/`.
   - Map every segment's `pose` strictly to sentence intent (`pointing` for statements, `curious` ONLY for questions, `shocked` for contrasts, `magnifier` for audits, `eureka` for solutions, `sign` for CTA).
   - Write `episodes/<episode_id>/episode.json` following `episodes/ep01_ecom_4_pillars/episode.json`.
5. **1-Command Build (Khâu 4):**
   - Run `python scripts/build_episode.py episodes/<episode_id>/episode.json`.
6. **Mandatory Visual QA (Khâu 5):**
   - Inspect BOTH `outputs/<episode_id>/qc_sheet_9grid.jpg` AND `outputs/<episode_id>/qc_closeup_1x1.jpg`.
   - Verify `ffprobe` shows `yuv420p`, `tv`, and all 3 `bt709` tags (`color_space`, `color_transfer`, `color_primaries`).
   - Only present the final MP4 + publish pack (title, caption, hashtags, pinned comment) once 0 visual/audio defects remain.
