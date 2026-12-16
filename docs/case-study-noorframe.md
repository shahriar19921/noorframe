# NoorFrame: An Open-Source AI Workflow Architecture for Structured Multimedia Storytelling

## Abstract

NOORFRAME is an open-source, instruction-driven workflow for planning faceless Islamic multimedia stories with large language models (LLMs) and external production tools. It addresses a practical coordination problem: a creator may have a topic, source material and access to generative tools, yet still need a repeatable way to turn those inputs into a coherent script, visual direction, scene prompts, motion instructions, sound plan and publishing package.

Rather than implementing a media-generation engine, NOORFRAME provides a structured set of Markdown instructions, references, templates and examples. Its central design principle is **“let the world carry the meaning”**: use environments, natural elements, architecture, material detail and deliberate camera movement to carry emotion, while maintaining source-first religious safeguards.

This case study documents the problem, architecture, workflow, validation approach, tests, limitations and a reproducible example. It describes the repository as implemented; roadmap items are not presented as shipped capabilities.

## 1. Problem definition

A multimedia creator typically works across several separate tasks:

- Establishing what can responsibly be said from source material.
- Writing narration that fits a target runtime and audience.
- Translating the narration into a consistent visual concept.
- Breaking that concept into timed scenes and usable image prompts.
- Specifying motion, camera behaviour, sound, transitions and editing.
- Adapting the finished plan to a platform and format.
- Reviewing religious accuracy, representation, continuity and media rights.

When these tasks are handled independently, outputs can become fragmented. A script may describe one emotional direction while the visuals suggest another; generated scenes may lack continuity; prompts may omit motion constraints; and religious or historical claims may be presented with more certainty than their sources support.

NOORFRAME addresses this as a **workflow-structure problem**, not as a model-training or media-rendering problem. It gives an LLM a repeatable production method and gives the creator explicit review points.

### Design objectives

1. **Source-first accuracy:** distinguish Quran, hadith, historical reporting, tafsir or scholarly interpretation, and creative narration.
2. **Production specificity:** make each scene actionable through timing, narration, composition, image prompt, motion prompt, sound and transition.
3. **Visual coherence:** establish a small visual system—palette, motifs, materials, lighting, camera grammar and continuity anchors—before writing scene prompts.
4. **Respectful representation:** encode boundaries for sacred subjects and avoid presenting generated imagery as historical evidence.
5. **Tool flexibility:** keep the workflow in Markdown so creators can adapt it to Claude and their chosen generation and editing tools.

## 2. System architecture

NOORFRAME is an **instruction and content architecture**, not a standalone application or autonomous agent. The repository supplies the specification; an LLM interprets the instructions and produces a plan; external tools are used for media production; and a human creator reviews the result.

### Logical architecture

```text
Creator brief + supplied source material
                 |
                 v
       NOORFRAME skill (SKILL.md)
                 |
       +---------+----------+
       |                    |
       v                    v
Reference knowledge     Task template
visual language         Shorts / long-form /
camera directions       Quranic stories
storytelling framework
Islamic guidelines
       |                    |
       +---------+----------+
                 |
                 v
       Structured production plan
       - creative brief
       - accuracy ledger
       - voiceover
       - visual bible
       - timed scene plan
       - image and motion prompts
       - sound and edit blueprint
       - platform package
                 |
                 v
       Human review and approval
                 |
                 v
 External image / video / voice / editing tools
                 |
                 v
       Final media and publication
                 |
                 v
       Creator-led quality review
```

### Components and responsibilities

| Component | Repository location | Responsibility |
|---|---|---|
| Orchestration instructions | `SKILL.md` | Defines role, principles, source handling, deliverables and output rules. |
| Visual reference | `references/visual-language.md` | Establishes visual motifs, materials, atmosphere and continuity conventions. |
| Camera reference | `references/camera-directions.md` | Guides framing and camera/motion language. |
| Story structure | `references/storytelling-framework.md` | Supports narrative and emotional progression. |
| Religious safeguards | `references/islamic-guidelines.md` | Defines source distinctions, verification and visual boundaries. |
| Task templates | `templates/` | Provide structured formats for Shorts, long-form and Quranic stories. |
| Worked examples | `examples/` | Demonstrate how the framework can be applied to a brief. |
| Automated checks | `tests/` and `.github/workflows/test.yml` | Check selected repository invariants on pushes and pull requests. |

The separation between the skill, references, templates and examples is intentional. The skill defines the process; references provide reusable conventions; templates shape task-specific output; and examples illustrate application without being treated as authoritative religious sources.

## 3. Workflow design

The production workflow is a sequence of explicit stages. It can be shortened for a simple reminder or expanded for a longer narrative.

### Stage 1 — Creative brief

Capture the topic, audience, platform, runtime, aspect ratio, language, core message, emotional tone, source material and visual concept. Missing information should be requested or stated as an assumption rather than silently invented.

### Stage 2 — Accuracy ledger

Record each religious or historical claim with:
- The script line or claim.
- Its category: Quran, hadith, established history, scholarly interpretation or creative narration.
- The reference or source.
- Verification status and caveats.

The marker `[VERIFY SOURCE]` is used when a claim cannot be verified. The workflow explicitly prohibits fabricated citations and requires human review before religious publication.

### Stage 3 — Voiceover and narrative structure

Write for natural spoken delivery and estimate runtime. The skill uses approximately 125–145 English words per minute as a starting estimate, adjustable for the requested pace. A suggested emotional arc is pattern interrupt, recognition, meaning, turn and invitation. This is a guide, not a fixed formula.

### Stage 4 — Visual bible

Before individual prompts, define:
- Three or four dominant colours.
- Two to four recurring motifs.
- Materials and environments.
- Lighting logic.
- Lens and framing language.
- Motion rhythm, transition motif and continuity anchors.
- Visual exclusions.

This stage is intended to reduce the feeling of unrelated generated clips assembled into one video.

### Stage 5 — Scene plan

Each scene should include a time range, voiceover, narrative purpose, composition, self-contained image prompt, image-to-video motion prompt, sound, transition and continuity note.

Image prompts specify the subject, environment, composition, framing, light, palette, materials, mood, aspect ratio and exclusions. Motion prompts distinguish camera movement from subject movement and state what remains still, the speed and physical constraints.

### Stage 6 — Edit, sound and platform package

The plan covers pacing, cut points, subtitle placement, sound layers, silence, voice treatment and the final frame. When requested, it also includes platform-specific titles, captions, descriptions, tags, hashtags and cover concepts. The framework does not promise virality or guaranteed reach.

### Stage 7 — Human quality assurance

Before production and publication, the creator checks source accuracy, religious visual boundaries, script-to-scene alignment, continuity, subtitle readability, audio clarity, licensing and respectful framing. Automated repository tests do not replace this review.

## 4. Validation mechanisms

NOORFRAME uses several different kinds of validation. They should not be confused with one another.

### 4.1 Instruction-level safeguards

The main skill and Islamic guidelines encode constraints such as:
- Never invent Quranic verses, hadith wording, authenticity grades, quotations, historical details or scholarly consensus.
- Distinguish source text from tafsir, historical reports, interpretation and creative narration.
- Mark unverified claims with `[VERIFY SOURCE]`.
- Never depict Allah or prophets, including through shadows, silhouettes, reflections, hands or representative point-of-view depictions.
- Do not present generated imagery as an authentic historical reconstruction.
- Recommend knowledgeable human review before publication.

These are instructions to the model and creator. They are not a machine-verified guarantee that every generated answer or image will comply.

### 4.2 Template-level review points

Templates include explicit fields for source maps, accuracy ledgers, visual bibles, scene plans and final review checklists. The Quranic story template additionally separates Quranic references from tafsir and other reports.

### 4.3 Repository-level automated checks

The Python test suite currently checks:
- Skill frontmatter and project identity.
- Required source-first accuracy language.
- Core production sections in the three templates.
- Presence of required reference files.
- Source-cautious and symbolic treatment in selected examples.
- README installation and test instructions.
- Relative Markdown link integrity across repository Markdown files.

### 4.4 Human validation

A knowledgeable reviewer must assess religious content. A creator must also inspect generated media, continuity, accessibility, licensing and final edits. A passing unit-test suite only confirms the selected repository checks; it does not certify the theological correctness or quality of a video.

## 5. Testing methodology

The repository uses Python's standard-library `unittest` framework. No third-party Python test dependency is required for the current checks.

### Local execution

Requirements: Python 3.10 or later.

```bash
python -m unittest discover -s tests -v
```

### Continuous integration

The GitHub Actions workflow in `.github/workflows/test.yml` runs on pushes and pull requests. It checks out the repository, configures Python 3.11 and executes the same unittest discovery command.

### Current test coverage

The current suite contains seven tests in `tests/test_content_rules.py`. Coverage is intentionally lightweight and repository-focused. It checks selected files and textual invariants; it does not execute Claude, call external AI providers, generate media, inspect video output, verify external URLs, or validate religious claims against source databases.

A successful CI run therefore means that these seven automated repository checks passed for that commit. It should not be described as end-to-end validation of the multimedia workflow.

## 6. Technical limitations and risks

1. **No media-generation runtime.** NOORFRAME produces instructions and production plans. Image, video and voice generation happen in external services or applications.
2. **LLM variability.** Outputs can vary by model, model version, context window, prompt wording and user-supplied files. The repository does not guarantee deterministic output.
3. **No automatic source verification.** The accuracy ledger and verification markers organise review; they do not independently authenticate a Quran reference, hadith or historical report.
4. **Human review remains essential.** Religious, historical, visual and editorial judgement cannot be delegated to the current automated tests.
5. **External-tool differences.** Prompt compatibility, aspect ratios, motion controls, upload limits, pricing, availability and licensing depend on the chosen provider and may change.
6. **Continuity is guidance, not enforcement.** A visual bible and continuity notes can improve consistency, but external generative systems may still change objects, geometry, characters or lighting between shots.
7. **Limited automated coverage.** The tests inspect repository structure and selected text rules. They do not measure audience retention, accessibility conformance, visual quality, factual completeness or production outcomes.
8. **No performance claims.** The project does not claim that using the framework increases views, engagement or conversion. Those outcomes require separate, controlled evaluation.

## 7. Reproducible examples

The following steps reproduce the repository checks and provide a repeatable way to request a sample production plan.

### 7.1 Obtain the repository

```bash
git clone https://github.com/shahriar19921/noorframe.git
cd noorframe
```

Alternatively, download the repository ZIP from GitHub and extract it.

### 7.2 Run the automated checks

```bash
python -m unittest discover -s tests -v
```

Record the commit SHA, Python version and test output when reporting a result. This makes it clear which repository state was tested.

### 7.3 Use the short-form template

Use `templates/youtube-shorts.md` for a vertical short. In Claude Code, place the repository skill files in the project's `.claude/skills/noorframe/` directory as described in the README. In Claude.ai, provide `SKILL.md` and the relevant references and template through the available project or conversation file-upload features.

Example request:

```text
Follow the NOORFRAME skill and use templates/youtube-shorts.md.

Create a 35-second vertical 9:16 reflective video about making dua
during a difficult period.

Audience: Muslim families and a general audience.
Language: English.
Visual approach: no people; use rain, wet stone, water, architecture
and reflected light.
Deliver: a concise voiceover, estimated runtime, accuracy ledger,
visual bible, timed scene plan, image prompts, motion prompts,
sound and transition notes, subtitles and final review checklist.

Do not invent Quran or hadith references. Separate religious claims
from creative narration. Mark anything that needs checking as
[VERIFY SOURCE]. Do not promise a particular outcome from dua.
```

### 7.4 Compare with the worked example

Open `examples/power-of-dua.md`. It demonstrates a 35-second reflective concept with a rain-slate, muted-jade and warm-amber palette; raindrops, a courtyard, a water channel and a doorway carry the emotional progression. The example is explicitly framed as a general reflection, not as a sourced claim that a particular dua guarantees a particular outcome. Any religious references added to a production version must be verified separately.

### 7.5 Reproducibility record

For a meaningful comparison between runs, record:
- NOORFRAME commit SHA or release tag.
- LLM product and model/version, where disclosed by the provider.
- Exact user brief and supplied source material.
- Template and reference files supplied.
- Any assumptions or follow-up instructions.
- Generated plan and human review notes.
- External media tools and settings used.

Because LLM outputs are not guaranteed to be deterministic, reproducibility here means documenting the inputs and environment—not promising byte-for-byte identical output.

## 8. Conclusion

NOORFRAME demonstrates how an LLM-assisted creative process can be organised as a version-controlled set of instructions, references, templates, examples and lightweight automated checks. Its contribution is workflow structure: it connects source handling, narrative design, visual continuity, scene-level production instructions and human review in one documented method.

The architecture deliberately stops short of claiming to be a media-generation platform, a religious verification engine or a guarantee of audience performance. Its reliability depends on transparent source handling, careful prompting, external-tool judgement and human review.

## Repository resources

- [Main README](../README.md)
- [Main skill](../SKILL.md)
- [Documentation hub](wiki/README.md)
- [Production workflow](wiki/production-workflow.md)
- [Islamic accuracy and visual safeguards](wiki/islamic-accuracy.md)
- [Short-form template](../templates/youtube-shorts.md)
- [Worked dua example](../examples/power-of-dua.md)
- [Automated tests](../tests/test_content_rules.py)
- [GitHub Actions workflow](../.github/workflows/test.yml)
- [Roadmap](../ROADMAP.md)
