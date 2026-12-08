# Getting Started

This guide takes you from downloading NOORFRAME to asking Claude for your first production plan.

## 1. What you need

- The NOORFRAME repository or a downloaded copy of it.
- Claude Code, Claude.ai, or another AI assistant that can work with Markdown instructions.
- Your preferred tools for image generation, video animation, voice recording or synthesis, and editing, if you intend to produce finished media.
- Reliable source material for any religious claims you want to include.

NOORFRAME itself does not generate media.

## 2. Download the project

1. Open the [NOORFRAME repository](https://github.com/shahriar19921/noorframe).
2. Select **Code**, then **Download ZIP**.
3. Extract the downloaded archive.
4. Open the extracted `noorframe` folder.

The main instruction file is `SKILL.md`. Keep the `references/` and `templates/` folders alongside it because the skill refers to them.

## 3. Use with Claude Code

For a project-specific Claude Code setup:

1. Create `.claude/skills/noorframe/` in the project where you want to use the skill.
2. Copy the NOORFRAME skill contents into that folder, preserving the internal structure.
3. Confirm that `SKILL.md`, `references/` and `templates/` are present.
4. Open the project in Claude Code.
5. Ask Claude to use NOORFRAME for your video brief.

Example:

```text
Use the NOORFRAME skill to plan a 45-second vertical Islamic video
about making dua during rain.

Audience: Muslim families and general audience.
Language: English.
Deliver: a voiceover, visual bible, timed scenes, image prompts,
motion prompts, camera directions, sound design, subtitles and
an editing timeline. Check religious claims and mark anything
that needs verification.
```

## 4. Use with Claude.ai

If you use Claude in a browser:

1. Download and extract the repository.
2. Start a Claude Project or conversation.
3. Upload `SKILL.md` and the relevant reference and template files using the upload features available to you.
4. Tell Claude to follow the NOORFRAME instructions and use the relevant template.
5. Provide your topic, audience, duration, platform, language and source material.

Available upload and Project features can vary by Claude product and plan. Follow the current instructions in your Claude interface.

## 5. Use with other tools

The framework is written in Markdown and can be adapted for other AI assistants and production platforms. Treat the prompts as creative direction, not a guarantee that a third-party tool will produce a particular result. Check provider capabilities, usage terms and media licences.

## 6. Prepare a useful brief

A strong request usually includes:

- **Topic:** What is the video about?
- **Purpose:** What should the viewer understand, feel or do?
- **Audience:** Who is it for?
- **Platform and format:** Shorts, Reels, TikTok or long-form.
- **Duration:** Target runtime.
- **Language:** Narration and on-screen text language.
- **Source material:** Quran references, hadith references or reliable historical sources.
- **Visual boundaries:** For example, no people, no faces, or a nature-led visual concept.
- **Deliverables:** Script only, scene prompts, or a complete production plan.

If key details are missing, the skill is instructed to ask concise questions or state reasonable assumptions.

## Next

Read the [Production workflow](production-workflow.md) to understand the full process and the [Islamic accuracy guide](islamic-accuracy.md) before working on religious material.
