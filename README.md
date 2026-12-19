# NOORFRAME

**A cinematic visual storytelling system for faceless Islamic videos.**

NOORFRAME is an open, instruction-driven creative framework for creators who want Islamic videos to feel emotionally powerful, visually distinctive, respectful and carefully sourced.

> **Creative principle: let the world carry the meaning.**

Instead of relying on generic stock-footage sequences, NOORFRAME builds visual stories through light, water, weather, architecture, natural materials, symbolic objects, texture, scale and deliberate camera movement.

## What's new in v0.2.0

- **Visual continuity bibles** — reusable palette, lighting, material, environment and motif anchors.
- **Cinematic presets** — starting points for reflective reminders, symbolic Quranic story environments, nature metaphors and emotional shorts.
- **Voice direction** — narration pacing, pauses, emphasis, pronunciation and scene timing, including an ElevenLabs handoff guide.
- **Motion prompt packs** — provider-neutral image-to-video patterns adaptable to Kling, Runway and other tools after checking their current documentation.
- **Timecoded production sheets** — a reusable scene-level handoff for image prompts, motion, sound, transitions and review.
- **End-to-end example** — a complete illustrative rain-and-dua production workflow.
- **Output preview** — a storyboard mock-up showing the kind of structured plan a compatible LLM may produce.

## Output preview

![NOORFRAME illustrative storyboard production-plan preview](docs/previews/storyboard-preview.svg)

This is an illustrative design mock-up, not a screenshot from Claude or ChatGPT, not a generated video and not proof that NOORFRAME itself renders media. See the [preview guide](docs/previews/README.md).

## What NOORFRAME helps you create

- Source-first story outlines and verification notes.
- Emotionally structured voiceovers and voice direction.
- A consistent visual bible and reusable cinematic presets.
- Scene-by-scene image-generation prompts.
- Image-to-video motion and camera-movement prompts.
- Timecoded scene production sheets.
- Sound design, subtitle, pacing and editing directions.
- Platform adaptations for Shorts, Reels, TikTok and long-form video.

**Important:** NOORFRAME creates production instructions and creative direction. It does not generate images, video or voice audio itself. Use your preferred AI and media tools for those steps.

## Download

1. Open the [NOORFRAME repository](https://github.com/shahriar19921/noorframe).
2. Select **Code → Download ZIP**.
3. Extract the archive and open the noorframe folder.
4. Start with SKILL.md and follow the getting-started guide.

## Use with Claude or ChatGPT

The framework is written in Markdown and can be used with Claude, ChatGPT or another compatible LLM that can accept project instructions and reference files.

1. Upload or add SKILL.md to your project/conversation.
2. Add the relevant files from references/ and templates/.
3. Give the model a topic, audience, language, duration, platform and source material.
4. Ask it to follow NOORFRAME and use the appropriate template.
5. Review the source ledger and production plan before generating any media.

For a detailed handoff, include templates/scene-production-sheet.md. For an end-to-end example, see examples/rain-and-dua-production.md.

Example prompt:

```text
Follow the NOORFRAME instructions. Create a 35-second vertical
video about making dua during a difficult period.

Audience: Muslim families and general audience.
Language: English. No people in the visuals.

Use the reflective reminder preset. Deliver:
a source/accuracy ledger, voiceover with delivery direction,
visual bible, five timed scenes, image prompts, motion prompts,
sound and transition notes, and a final human review checklist.

Do not invent Quran or hadith references. Mark anything
unverified as [VERIFY SOURCE]. Do not promise a specific
outcome from dua.
```

### Claude Code

Copy the project skill into your Claude Code project's .claude/skills/noorframe/ directory, preserving SKILL.md, references/ and templates/.

### Claude.ai

Add SKILL.md and the relevant reference/template files to a Claude Project or conversation using the upload features available in your account.

### ChatGPT and other compatible LLMs

Upload SKILL.md and the relevant supporting Markdown files, then explicitly ask the model to follow the NOORFRAME workflow. Feature availability depends on the product and plan.

NOORFRAME is an instruction pack, not a native Claude or ChatGPT plugin, and it does not guarantee identical outputs across models.

## Publishing a GitHub release

The repository includes a manual release workflow. To publish a version, open **Actions → Publish NOORFRAME release → Run workflow**, select the main branch, enter the semantic version tag (for this release: v0.2.0), and confirm whether it is a prerelease. The workflow creates the version tag and GitHub Release from the selected commit using RELEASE_NOTES.md. The v0.2.0 release is not public until this workflow completes successfully.

## Project documentation

- [Documentation hub](docs/wiki/README.md)
- [Technical case study](docs/case-study-noorframe.md)
- [Output preview gallery](docs/previews/README.md)
- [v0.2.0 release notes](RELEASE_NOTES.md)
- [Changelog](CHANGELOG.md)
- [Roadmap](ROADMAP.md)
- [Accessibility statement](ACCESSIBILITY.md)
- [Public launch kit](LAUNCH_KIT.md)

## Repository structure

- SKILL.md — main orchestration instructions.
- references/ — visual language, Islamic guidelines, camera direction, cinematic presets, voice direction and motion prompt packs.
- templates/ — Shorts, long-form, Quranic stories and scene production sheet.
- examples/ — worked production examples.
- docs/previews/ — illustrative output preview.
- tests/ — automated repository checks.
- .github/workflows/test.yml — GitHub Actions test workflow.

## Religious integrity and responsible use

- Never depict Allah or prophets. Follow references/islamic-guidelines.md.
- Never invent Quranic verses, hadith wording, authenticity grades, quotations, historical details or scholarly consensus.
- Distinguish Quranic text from tafsir, historical reports, interpretation and creative narration.
- Do not present generated imagery as authentic historical reconstruction.
- Have religious material reviewed by a knowledgeable person before publication.
- Check rights and terms for generated or third-party images, video, voice and music.

Automated checks cannot establish theological correctness. Human review remains essential.

## Run the tests

Requires Python 3.10 or later:

```bash
python -m unittest discover -s tests -v
```

The tests check selected repository structure, required content safeguards, templates, examples and internal Markdown links. They do not execute Claude or ChatGPT, authenticate religious sources, generate media or evaluate rendered videos.

## Roadmap

The next planned iteration is v0.3.0, focused on prompt completeness and consistency checks, long-form chapter planning, platform export checklists and further examples. See ROADMAP.md.

## Contributing and licence

See CONTRIBUTING.md. The project is released under the MIT licence; see LICENSE.

---

**NOORFRAME — let the world carry the meaning.**
