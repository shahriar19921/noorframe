# NOORFRAME v0.1.0 — Initial public release

**A cinematic visual storytelling system for faceless Islamic videos.**

NOORFRAME is an open creative framework and Claude skill that helps creators plan emotionally engaging, visually distinctive, source-first Islamic videos.

## What's included

- Core Claude skill instructions in `SKILL.md`
- A distinctive visual language built around elemental and symbolic storytelling
- Islamic content and source-verification safeguards
- Camera direction and storytelling references
- Templates for YouTube Shorts, cinematic long-form videos, and Quranic stories
- Worked examples, including the stories of Musa and Yusuf and a short piece about the power of dua
- A lightweight automated content-rule test suite and GitHub Actions workflow

## What it does — and doesn't do

NOORFRAME creates structured creative direction and production instructions: voiceover plans, visual bibles, scene prompts, motion prompts, sound design, and editing guidance.

It does **not** generate finished images, video, or voice audio itself. Use it with your preferred AI generation and editing tools.

## Islamic content principles

- Never depict Allah or the Prophets.
- Do not invent Quranic verses, hadith, historical facts, or religious attributions.
- Clearly distinguish Quran, hadith, tafsir, historical reports, interpretation, and creative narration.
- Flag uncertain claims for verification rather than presenting them as fact.
- Use symbolic environments and respectful visual storytelling.

## Get started

1. Download the source using **Code → Download ZIP** on the repository page.
2. Extract the ZIP.
3. Read `SKILL.md` and the relevant files in `references/` and `templates/`.
4. Add the skill folder to your Claude Code project, or upload the relevant files to a Claude Project/conversation.
5. Ask Claude to follow NOORFRAME when developing your next video.

Full instructions: [README.md](README.md).

## Roadmap

The next planned iteration focuses on stronger visual continuity tools, cinematic presets, voice-direction guidance, motion-prompt packs, and production-ready scene sheets. These are roadmap items, not features included in v0.1.0.

See [ROADMAP.md](ROADMAP.md).

## Feedback and contributions

Creators are welcome to try the framework, report issues, suggest improvements, and contribute examples. Please review [CONTRIBUTING.md](CONTRIBUTING.md).

---

**Release status:** Initial public framework release. Automated content-rule tests are included; this release has not been independently validated through end-to-end generation in every third-party AI/video tool.
