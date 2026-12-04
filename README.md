# NOORFRAME

A cinematic visual storytelling system for faceless Islamic videos, designed as an open Claude skill and tool-agnostic production framework.

**Creative principle: let the world carry the meaning.** Use light, water, weather, architecture, natural materials, symbolic objects, texture, scale, and camera movement—not generic stock-footage montages.

## What it creates
- Source-first Islamic story outlines and verification notes
- Emotionally structured voiceovers
- A consistent visual bible for each video
- Scene-by-scene image and image-to-video prompts
- Camera, sound, subtitle, pacing, and editing directions
- Adaptations for Shorts, Reels, TikTok, and long-form video

NOORFRAME creates production instructions; it does not generate media itself.

## Signature visual language
- Elemental storytelling: light, water, wind, sand, stone, shadow, paper, and textiles
- Architectural memory: arches, courtyards, thresholds, passages, and distant city geometry
- Tactile macro cinematography: droplets, grain, fibres, ink, and weathered surfaces
- One visual world per film: limited palette, recurring motifs, consistent lens language
- Restraint over spectacle: purposeful negative space, natural sound, deliberate motion

This is an original creative framework, not a claim that no similar aesthetic exists anywhere online.

## Use with Claude
### Claude Code
1. Download or clone this repository.
2. Copy the noorframe skill folder (the repository root containing SKILL.md and references) into your project's .claude/skills/noorframe/ directory, or follow Claude Code's current skill installation guidance.
3. Ask Claude to use the NOORFRAME skill.

Example request:

    Use NOORFRAME to create a 45-second vertical video about making dua during rain.
    Audience: Muslim families and general audience. Language: English.
    Deliver voiceover, 7 scenes, image prompts, motion prompts, sound design,
    subtitles, and a religious fact-check checklist.

### Claude.ai
Upload SKILL.md and the relevant reference files to a Claude Project's knowledge, or paste the instructions into your workflow. Skill import options may vary by Claude product and plan.

### Other tools
Markdown instructions are tool-agnostic and can be adapted to your image, video, voice, and editing tools.

## Repository map
- SKILL.md — main Claude skill
- references/ — visual language, religious guidelines, camera, storytelling
- templates/ — Shorts, long-form, Quranic story production templates
- examples/ — illustrative visual treatments
- tests/ — automated repository checks

## Religious integrity
Never invent Quranic verses, hadith wording, authenticity grades, quotations, historical details, or scholarly consensus. Distinguish Quranic text from tafsir, historical reports, interpretation, and creative narration. Never depict Allah or prophets. Generated imagery must not be presented as authentic historical reconstruction. Human religious review remains essential.

## Tests
Requires Python 3.10+:

    python -m unittest discover -s tests -v

Tests validate repository structure and content safeguards; they do not prove theological correctness or guarantee visual quality.

## Licence
MIT. See LICENSE.

**NOORFRAME — let the world carry the meaning.**
