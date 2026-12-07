# Accessibility

Accessibility matters because NOORFRAME should be usable by as many creators and contributors as possible, including people who use assistive technology, keyboard navigation, captions, transcripts, or different ways of reading and interacting with content.

NOORFRAME is primarily a collection of Markdown instructions, references, templates, and examples rather than a standalone application. This statement explains the accessibility practices we aim to follow in the repository, what contributors can do, how to report barriers, and what has and has not been tested. We welcome feedback from people who encounter barriers; you do not need to explain or disclose a disability.

## Priorities

We prioritise making project information easy to find, understand, navigate, and reuse.

Our practices include:

- Use clear headings in a logical order and descriptive link text.
- Write in plain language, explain specialist terms, and avoid relying on visual appearance alone to communicate meaning.
- Keep instructions available as text wherever possible. Important information should not exist only inside an image, audio clip, or video.
- Add useful alternative text to informative images. Treat decorative images as decorative where the publishing platform supports that distinction.
- Encourage captions and transcripts for spoken video or audio, and clear subtitle placement and readable text in video-production guidance.
- Keep tables simple and provide an equivalent explanation when a table would be difficult to navigate.
- Avoid instructions that depend only on colour, sound, mouse movement, or precise timing.
- Consider keyboard use, screen-reader navigation, zoom, contrast, and different reading needs when reviewing documentation and examples.

We want to improve access over time. We have not completed a formal accessibility audit and do not claim conformance to WCAG or any other accessibility standard.

## Contributor expectations

Accessibility is part of the quality of a contribution, not a separate feature to add later.

When contributing documentation, templates, examples, or other user-facing material:

1. Use descriptive headings and meaningful link text. Avoid link labels such as "click here" when a clearer destination can be named.
2. Add concise, useful alt text for informative images and diagrams. Do not put essential instructions only in an image.
3. Use plain language, short paragraphs, and lists where they make information easier to follow.
4. Do not use colour, position, shape, or sound as the only way to communicate an instruction or status.
5. For audio or video examples, include captions or a transcript when practical. Identify any known gaps rather than implying that media is fully accessible.
6. Keep tables readable and avoid unnecessarily complex merged cells.
7. Check links and Markdown structure before submitting a change. For substantial user-facing changes, explain what accessibility considerations you checked in the pull request.

The repository's automated tests currently check selected content rules, repository structure, and internal links. They are not an accessibility test suite and do not evaluate screen-reader, keyboard, contrast, caption, or generated-media accessibility. Do not describe a contribution as accessibility-tested unless the relevant checks were actually performed and their scope is stated.

## Reporting accessibility issues

If any part of NOORFRAME's repository, documentation, templates, examples, or published project material creates a barrier, please report it through [GitHub Issues](https://github.com/shahriar19921/noorframe/issues). You can open an issue with the title prefix **Accessibility:** so the maintainer can identify it.

Helpful details include:

- The page, file, section, or task where you encountered the barrier.
- What you were trying to do and what happened instead.
- What you expected to happen.
- Your browser, operating system, and device, if relevant.
- The assistive technology or input method involved, if you are comfortable sharing it.
- A suggested improvement, if you have one.

Screenshots, recordings, and other attachments are optional. Please do not include private or sensitive information. You do not need to disclose a diagnosis or explain why you use a particular tool.

If you cannot use GitHub Issues, you may use the repository's other public contact or discussion route if one is available. Do not post private personal information in a public issue.

### Severity

You do not need to assign a severity level when reporting an issue. The maintainer will confirm priority during triage.

- **Critical:** A major barrier prevents people from accessing essential project information or completing a core task, and there is no reasonable workaround.
- **High:** An important task is very difficult or impossible for some people, but a partial workaround exists.
- **Medium:** A barrier makes a task confusing, slow, or unnecessarily difficult, but the task can still be completed.
- **Low:** A minor clarity or usability improvement that does not substantially block a task.

These labels help organise work; they are not fixed response-time promises.

### How we respond

The project is maintained on a best-effort basis by a small maintainer team. We aim to:

- Acknowledge accessibility reports when we review incoming issues.
- Ask follow-up questions only when more information is needed to understand the barrier.
- Confirm the issue's priority and share whether it is being investigated, planned, or cannot currently be addressed.
- Share a workaround when one is known.
- Update the issue if the proposed fix or timing changes.
- Invite the reporter to check the change when a fix is available, where practical.

We do not currently offer a guaranteed response or resolution deadline. Urgent barriers will be considered in light of their impact and the maintainer's capacity.

## Ownership and maintenance

The repository owner acts as the accessibility maintainer for NOORFRAME. This includes reviewing accessibility reports, considering accessibility during documentation and template changes, and updating this statement when project practices change.

Accessibility is reviewed when a relevant issue is reported, during review of substantial user-facing changes, and at least once for each planned release. If maintainership changes, responsibility for accessibility issues and this document should transfer to the new project maintainer.

## Supported environments

NOORFRAME is distributed as Markdown and related text files in a public GitHub repository. The content can be read through GitHub's website or downloaded and opened in a Markdown-capable text editor.

We have not formally evaluated specific browser and operating-system combinations, screen readers, magnification tools, voice control, switch devices, or other assistive technologies. The accessibility of the GitHub interface, local editor, AI assistant, media-generation service, and video editor depends on those separate products and their configurations.

We therefore do not claim tested support for a particular assistive-technology combination. If you find a barrier in a specific environment, please report the details so we can understand and document it.

## Known limitations

The following limitations are known:

- **No formal accessibility audit:** The repository has not undergone a complete accessibility evaluation. The current automated tests do not assess accessibility.
- **Third-party tools are outside this repository's control:** Claude and other AI assistants, image and video generators, voice services, and editing applications have their own interfaces and accessibility support. NOORFRAME cannot guarantee that those tools are accessible.
- **Generated media needs human review:** The framework can recommend captions, transcripts, readable subtitles, and clear visual communication, but it does not create or verify finished media. Creators should check the accessibility of each published video.
- **Examples are production guidance, not accessible finished media:** A prompt or storyboard does not guarantee that the resulting image, video, voiceover, or subtitles will be accessible.
- **Some visual guidance may need an equivalent description:** When an example relies on visual references, contributors should provide enough written context to understand its purpose.

Where possible, use a transcript or text summary as an alternative to audio or video, and describe important visual information in the accompanying text. Please report additional barriers so this section can be kept current.

## Feedback and improvements

Suggestions for improving this statement or NOORFRAME's accessibility practices are welcome. Please open a GitHub issue using the **Accessibility:** title prefix, or include accessibility considerations in a pull request.

If you are proposing a general improvement rather than reporting an active barrier, explain who it may help and what experience it would improve. We will review suggestions as part of ongoing project maintenance.

Thank you for helping make NOORFRAME more accessible.
