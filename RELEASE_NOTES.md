# NOORFRAME v0.2.0 — Production Workflow Upgrades

**A cinematic visual storytelling system for faceless Islamic videos.**

NOORFRAME v0.2.0 develops the original instruction pack into a more structured production-planning workflow. It helps creators move from a topic and source material to a documented creative brief, visual continuity bible, voice direction, timed scene plan and production handoff.

## What's new

### 1. Visual continuity and cinematic presets
- Added a reusable cinematic preset library.
- Added guidance for palettes, materials, lighting logic, recurring motifs, camera grammar and continuity anchors.
- Included starting points for reflective reminders, symbolic Quranic story environments, nature metaphors and emotional short-form videos.

### 2. Voice direction and ElevenLabs handoff
- Added delivery, pacing, pause, emphasis and pronunciation guidance.
- Added scene-level voice timing and a practical voice-platform handoff checklist.
- NOORFRAME provides direction and narration text; audio generation remains the responsibility of the selected voice platform.

### 3. Image-to-video motion prompt packs
- Added reusable patterns for locked-camera environmental motion, slow push-ins, lateral reveals, pull-backs, water/rain detail and match-cut planning.
- Guidance is provider-neutral and can be adapted to Kling, Runway or other tools.
- Provider-specific controls and compatibility must be checked against current official documentation.

### 4. Timecoded production sheets
- Added a reusable scene production sheet for narration, timecodes, composition, image prompts, motion prompts, sound, transitions, continuity and approval status.

### 5. End-to-end example
- Added examples/rain-and-dua-production.md, demonstrating a full illustrative workflow from brief and accuracy ledger to scene planning, motion direction, voice handoff and human QA.

### 6. Visual output preview
- Added an illustrative storyboard/production-plan preview under docs/previews/.
- The preview is a design mock-up showing the type of structured plan a compatible LLM may produce when supplied with NOORFRAME instructions.
- It is not a screenshot from Claude or ChatGPT, not a rendered video, and not evidence that NOORFRAME generates media itself.

## What NOORFRAME does — and does not do

NOORFRAME creates structured creative direction and production instructions: source notes, voiceover plans, visual bibles, timecoded scenes, image prompts, motion prompts, sound design and editing guidance.

It does **not** generate finished images, video or voice audio. Use it with your preferred AI generation and editing tools.

## Islamic content principles

- Never depict Allah or prophets.
- Do not invent Quranic verses, hadith, historical facts or religious attributions.
- Clearly distinguish Quran, hadith, tafsir, historical reports, interpretation and creative narration.
- Flag uncertain claims for verification rather than presenting them as fact.
- Use symbolic environments and respectful visual storytelling.
- Obtain knowledgeable human review before religious publication.

## Get started

1. Download the source using Code → Download ZIP on the repository page.
2. Extract the ZIP.
3. Read SKILL.md and the relevant files in references/ and templates/.
4. Add the skill folder to your Claude Code project, or upload the relevant files to a Claude Project/conversation.
5. Ask Claude or another compatible LLM to follow NOORFRAME when developing your next video.

Full instructions: README.md.

## Validation and limitations

The repository includes automated tests for selected file structure, required content safeguards, templates, examples and relative Markdown links. These checks do not execute Claude, authenticate religious sources, generate media or evaluate rendered videos. Human review remains essential.

## Feedback and contributions

Creators are welcome to try the framework, report issues, suggest improvements and contribute examples. Please review CONTRIBUTING.md.

---

**Release status:** Production workflow upgrade. External end-to-end media generation has not been independently validated across all third-party tools.
