# Image-to-Video Motion Prompt Packs

These provider-neutral prompt patterns can be adapted for tools such as Kling or Runway. They are not claims about current provider-specific features, settings, model versions or limits. Check each provider's current documentation and terms before use.

## Universal motion prompt structure

1. **Preserve:** identify the image elements that must remain unchanged.
2. **Subject motion:** describe one primary physical movement.
3. **Environmental motion:** specify wind, rain, water, fabric, clouds or particles only when relevant.
4. **Camera motion:** choose one movement and direction.
5. **Timing:** state duration and speed in plain language.
6. **Constraints:** prevent geometry changes, object duplication, flicker, warping and unwanted additions.

## Pack A — Locked camera, living environment

**Use for:** rain, water, clouds, foliage and contemplative scenes.

Template:
`Preserve the original composition and all fixed objects. Keep the camera locked. Animate only [named environmental element] with subtle, physically plausible movement. Maintain stable geometry, lighting and material texture. No new objects, no flicker, no warping, no text.`

## Pack B — Slow cinematic push-in

**Use for:** a meaningful object, doorway or architectural detail.

Template:
`Preserve the exact subject, proportions and environment. Perform a very slow, smooth forward camera push over [duration]. The subject remains unchanged. Only [small environmental movement] is animated. Keep straight lines and architecture stable. No morphing, no added people, no flicker.`

## Pack C — Lateral reveal

**Use for:** a passage, courtyard or landscape.

Template:
`Preserve scene geometry and the existing object layout. Move the camera slowly from [start direction] toward [end direction] to reveal [existing element]. Do not invent new architecture or objects. Keep parallax subtle and physically consistent. No sudden zoom, warping or flicker.`

## Pack D — Gentle pull-back

**Use for:** release, perspective or a reflective ending.

Template:
`Maintain the exact scene identity, palette and lighting. Slowly pull the camera backward over [duration], revealing more of the existing environment without changing its structure. Keep all objects stable. Environmental motion remains subtle. No new objects, no geometry distortion, no text.`

## Pack E — Water / rain detail

**Use for:** macro details and material transitions.

Template:
`Keep the camera and surface geometry stable. Animate [specific droplets/ripples/flow] with natural scale, direction and speed. Preserve reflections and texture. Do not transform the surface into another object. No exaggerated splashes, flicker, duplication or melting.`

## Pack F — Match-cut transition concept

Use two separately generated shots. Do not assume the video model can create a reliable edit transition in one generation.

- Shot A ends on a clearly defined shape, direction or texture.
- Shot B begins with a related shape, direction or texture.
- The editor performs the cut or dissolve.
- Keep colour, movement direction and visual weight aligned.

## Provider adaptation notes

- Write the core prompt in plain language first.
- Add provider-specific syntax only after checking current official documentation.
- Do not promise identical results across providers.
- Generate short tests before committing to a full sequence.
- Review frame stability, unwanted objects, text artefacts and continuity manually.
