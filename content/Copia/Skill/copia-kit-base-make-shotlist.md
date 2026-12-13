---
copia.Skill.id: <copia/Skill/copia-kit-base-make-shotlist>
copia.Skill.title: "Make a Shotlist"
copia.Skill.description: "How to write a ScenarioTake, a Brief and a Shotlist, and fire it with coquette."
copia.Skill.invocability: "both"
copia.Skill.allowedTools: "Read Write Edit Bash Glob Grep"
copia.Skill.cue:
  - "Writing a Shotlist"
  - "Firing a set of images"
copia.Skill.kitManaged: true
---

# copia-kit-base-make-shotlist

**This skill is kit managed. Do not edit or change. Edits will be discarded.**

A Shotlist is the list of prompts for one set, one shot per line.

Every set comes from a Scenario, through a ScenarioTake, a Brief and a Shotlist. What each one
names in `relatedToId`:

| document | its `relatedToId` names |
|---|---|
| ScenarioTake | the Scenario, at least one Skill (the maker skill this take runs), its Brief, exactly one Place, at least one Being, at least one Outfit, and any Item held |
| Brief | the ScenarioTake, and the same Beings, Place, Outfits and Items |
| Shotlist | the Brief |

Nothing is fired until all four exist. A save is refused when a take is missing one of its links.

`git lex create` writes more fields than the examples below. Fill the ones shown; the others can
stay empty.

## 1 · Write the ScenarioTake

A ScenarioTake is one attempt at a Scenario. Use a Scenario in `Copia/Scenario/`, or write one with
[copia-kit-base-make-scenario](/Copia/Skill/copia-kit-base-make-scenario.md).

```bash
git lex create scenariotake <take-id>
```

```markdown
---
copia.ScenarioTake.id: <copia/ScenarioTake/<take-id>>
copia.ScenarioTake.title: "<a short name>"
copia.ScenarioTake.relatedToId:
  - <copia/Scenario/<scenario-id>>
  - <copia/Skill/<maker-skill-id>>
  - <copia/Brief/<brief-id>>
  - <copia/Place/<place-id>>
  - <copia/Being/<being-id>>
  - <copia/Outfit/<outfit-id>>
---

## Intent
What this take is reaching for.

## Prediction
What you expect to land, and what you think is risky.
```

The Brief is the one you write in step 2; save the take and the Brief together. Write Intent and
Prediction before anything is fired. A take written after its set has already
fired says so in its first line, and writes "none written before firing" under `## Prediction`.

A figure that wears nothing still needs an Outfit in the take: make one with no Items
([copia-kit-base-make-outfit](/Copia/Skill/copia-kit-base-make-outfit.md)).

## 2 · Write the Brief

```bash
git lex create brief <brief-id>
```

```markdown
---
copia.Brief.id: <copia/Brief/<brief-id>>
copia.Brief.title: "<a short name>"
copia.Brief.relatedToId:
  - <copia/ScenarioTake/<take-id>>
  - <copia/Place/<place-id>>
  - <copia/Being/<being-id>>
  - <copia/Outfit/<outfit-id>>
---

## The brief
What this set is to do: the Being, Place and Outfit, the Scenario's acts with the number of shots
in each, and anything else the maker must follow.

## Why
A line on what you are reaching for.
```

A maker is handed a Brief that already exists and skips steps 1 and 2.

## 3 · Plan the shots

Give each act the number of shots the Scenario names. Within an act, change one thing per shot:
the pose, the action, the facing or the crop. Keep the camera position steady across the set,
unless the Brief says the camera moves.

## 4 · Write the prompts

Prompts follow [copia-kit-base-krea2-prompting](/Copia/Skill/copia-kit-base-krea2-prompting.md).

## 5 · Create the Shotlist

```bash
git lex create shotlist <shotlist-id>
```

```markdown
---
copia.Shotlist.id: <copia/Shotlist/<shotlist-id>>
copia.Shotlist.title: "<name>"
copia.Shotlist.shotlistMedium: image
copia.Shotlist.relatedToId:
  - <copia/Brief/<brief-id>>
---

## The lines
SUBJECT: An image of a woman in THE BACK GARDEN. WOMAN: MARA. ... CROP: [13:16] portrait.
<pan/Image/ab12cd34> denoising_strength=0.4: SUBJECT: An image of a woman in THE BACK GARDEN. ...

## Notes
```

Under `## The lines`, one shot per line and nothing else: no numbers, no bullets, no code fence.
Each line is one of two forms:

- `prompt`: the whole line is the prompt, sent exactly as written.
- `<pan/Image/ID> setting=value ...: prompt`: built from that picture in Pan, keeping its shape.
  Settings are optional: `denoising_strength` (0 to 1, lower keeps more of the picture; the server
  default is 0.75), `seed`, `subseed`, `subseed_strength`, `batch_size` (1 to 4).

Under `## Notes`, anything about this firing: what departed from the Brief, and why.

## 6 · Read it back

Read the whole list from the top. Check that each shot follows from the one before, and fix any
line that jumps.

## 7 · Fire it

From the repo root, do a dry run first and check that it shows the number of lines you wrote:

```bash
coquette image -n --shotlist '<copia/Shotlist/<shotlist-id>>' --aspect portrait
```

Then the same command without `-n`.

- The pictures join a set named after the Shotlist. Add `--set-id <name>`, once or more, to put
  them in other sets too.
- `--aspect` is `portrait` (1664x2048), `square` (1856x1856) or `landscape` (2048x1664), and the
  `CROP:` in every line matches it. Leave `--aspect` off when any line starts from a picture.
- `--batch N` makes N images per shot. `--variation` (0.0 to 1.0) sets how far they differ.

## 8 · Save

```bash
git lex save "fired <shotlist-id>"
```

A maker skips this step; the orchestrator saves.
