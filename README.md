# NOORFRAME

**A cinematic visual storytelling system for faceless Islamic videos.**

NOORFRAME is an open creative framework and Claude skill for creators who want Islamic videos to feel emotionally powerful, visually distinctive, respectful, and carefully sourced.

> **Creative principle: let the world carry the meaning.**

Instead of relying on generic stock-footage sequences, NOORFRAME builds visual stories through light, water, weather, architecture, natural materials, symbolic objects, texture, scale, and deliberate camera movement.

## Documentation

- [NOORFRAME documentation hub](docs/wiki/README.md) — getting started, workflow, creative framework, Islamic safeguards, templates, roadmap, contribution guidance, and FAQ.
- [Technical case study](docs/case-study-noorframe.md) — problem definition, system architecture, workflow design, validation, tests, limitations and reproducible examples.

## Release and launch resources

- [Accessibility statement](ACCESSIBILITY.md)
- [v0.1.0 release notes](RELEASE_NOTES.md)
- [Public launch kit](LAUNCH_KIT.md)
- [Project roadmap](ROADMAP.md)

## What NOORFRAME helps you create

- Source-first Islamic story outlines and verification notes
- Emotionally structured voiceovers
- A consistent visual bible for each video
- Scene-by-scene image-generation prompts
- Image-to-video animation and camera-movement prompts
- Sound design, subtitle, pacing, and editing directions
- Platform adaptations for YouTube Shorts, Instagram/Facebook Reels, TikTok, and long-form video

NOORFRAME creates production instructions and creative direction. It does not generate images, video, or voice audio itself; use your preferred AI and editing tools for those steps.

## Signature visual language

- **Elemental storytelling:** light, water, wind, sand, stone, shadow, paper, and textiles.
- **Architectural memory:** arches, courtyards, thresholds, passages, and distant city geometry.
- **Tactile macro cinematography:** droplets, grain, fibres, ink, and weathered surfaces.
- **One visual world per film:** limited palette, recurring motifs, consistent lens language.
- **Restraint over spectacle:** purposeful negative space, natural sound, deliberate motion.

This is an original creative framework, not a claim that no similar aesthetic exists anywhere online.

## Download NOORFRAME

You do not need to know Git or use the command line to download it.

1. Open the [NOORFRAME GitHub repository](https://github.com/shahriar19921/noorframe).
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Once downloaded, extract/unzip the folder.
5. Open the extracted **noorframe** folder. The main instruction file is `SKILL.md`.

You can also download individual files directly from GitHub if you only need the main skill and selected references.

## Use NOORFRAME with Claude

### Option A — Claude Code (recommended for a project)

1. Download and extract the repository, or clone it with Git.
2. In the project where you use Claude Code, create this folder if it does not already exist:
   `.claude/skills/noorframe/`
3. Copy the NOORFRAME skill files into that folder. Keep the folder structure, including `SKILL.md`, `references/`, and `templates/`.
4. Open that project in Claude Code.
5. Ask Claude to use the NOORFRAME skill to plan your video.

Example prompt:

```text
Use the NOORFRAME skill to create a 45-second vertical Islamic video
about making dua during rain.

Audience: Muslim families and general audience.
Language: English.
Deliver: an emotionally engaging voiceover, a visual bible,
7 timed scenes, image prompts, image-to-video prompts,
camera directions, sound design, subtitles, and an editing timeline.
Check religious claims and clearly mark anything that needs verification.
```

### Option B — Claude.ai

If you use Claude in the browser rather than Claude Code:

1. Download and extract the repository.
2. Start a Claude Project or a new conversation.
3. Add `SKILL.md` and the relevant files from `references/` and `templates/` to the Project knowledge or conversation, using the file-upload options available in your Claude account.
4. Tell Claude: **"Follow the NOORFRAME instructions in the uploaded files. Use the relevant template for my video."**
5. Give Claude your topic, duration, platform, language, audience, and any source material.

Claude's available upload and project features may vary by product and plan. This repository is a Claude skill/instruction pack; it is not a native Claude plugin or a one-click extension.

### Option C — Other AI and production tools

The framework is written in Markdown and is tool-agnostic. You can adapt the prompts for your preferred image generator, video generator, voice platform, and editor. Always check each provider's terms, output limits, and media licences.

## Example request for your first video

```text
Use NOORFRAME to produce a 30-second YouTube Short about patience
during hardship. Make it emotionally moving but never guilt-trip
the viewer. Create a distinctive visual concept without people:
use weather, water, architecture, and light. Include a complete
voiceover, timed scene plan, image prompts, motion prompts,
sound design, subtitle placement, and a final religious accuracy checklist.
```

## What's included now

- `SKILL.md` — main Claude skill and production workflow
- `references/` — visual language, Islamic guidelines, camera directions, storytelling framework
- `templates/` — YouTube Shorts, cinematic long-form, and Quranic story templates
- `examples/` — illustrative briefs for dua and symbolic treatments of the stories of Musa and Yusuf
- `tests/` — automated repository checks
- `.github/workflows/test.yml` — GitHub Actions workflow to run the checks on pushes and pull requests

## Roadmap: what to expect next

The roadmap is a set of planned improvements, not features already included in this release. Progress will be reflected here as releases are published.

### Planned for v0.2 — Production workflow upgrades

- **Visual continuity bible:** reusable environment, prop, palette, lighting, and composition descriptions to help keep scenes consistent across a full video.
- **Cinematic preset library:** distinctive visual treatments for reflective reminders, Quranic story environments, historical context, nature-based metaphors, and emotional short films.
- **ElevenLabs voice direction:** pacing, pauses, emphasis, pronunciation notes, and scene-level voiceover timing. NOORFRAME will provide direction and text, not generate audio.
- **Image-to-video prompt packs:** structured motion prompts for tools such as Kling and Runway, with tool-specific guidance where appropriate and without assuming provider features never verified.
- **Scene production sheets:** clearer handoff tables with timecodes, narration, image prompt, motion prompt, sound, transition, and continuity notes.
- **Expanded end-to-end examples:** complete sample workflows from research and script through prompts and editing plan.

### Planned for v0.3 — Creator workflow and quality improvements

- Reusable character and environment continuity profiles where human characters are appropriate and religious visual boundaries permit them.
- More detailed long-form chapter planning and retention pacing.
- Platform-specific export and publishing checklists for Shorts, Reels, TikTok, and long-form YouTube.
- Prompt quality checks for missing scene details, inconsistent visual direction, and unsupported religious claims.
- More example projects and community-contributed presets reviewed against the project guidelines.

### Longer-term ideas

- Optional prompt adapters for additional image and video tools.
- A visual continuity worksheet that can be reused between projects.
- Community contributions for languages, subtitles, and culturally appropriate visual references.
- A lightweight production planner that turns an approved script into a shot-by-shot checklist.

**How to follow progress:** watch or star the [GitHub repository](https://github.com/shahriar19921/noorframe) and check [Issues](https://github.com/shahriar19921/noorframe/issues) and [Releases](https://github.com/shahriar19921/noorframe/releases) for updates. Feature requests and constructive contributions are welcome.

## Religious integrity and responsible use

- Never depict Allah or prophets. Follow the safeguards in `references/islamic-guidelines.md`.
- Never invent Quranic verses, hadith wording, authenticity grades, quotations, historical details, or scholarly consensus.
- Distinguish Quranic text from tafsir, historical reports, interpretation, and creative narration.
- Do not present generated imagery as an authentic historical reconstruction.
- Have religious material reviewed by a knowledgeable person before publication.
- Check the rights and terms for generated or third-party images, video, voice, and music.

Automated checks cannot establish theological correctness. Human review remains essential.

## Run the tests

Requires Python 3.10 or later:

```bash
python -m unittest discover -s tests -v
```

The tests check repository structure, key content safeguards, templates, and internal links. They do not prove that generated videos look excellent or that every religious claim is correct.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please keep religious accuracy, respectful representation, and practical production quality at the centre of every contribution.

## Licence

MIT. See [LICENSE](LICENSE).

---

**NOORFRAME — let the world carry the meaning.**
