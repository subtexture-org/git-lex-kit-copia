---
copia.Skill.id: <copia/Skill/copia-kit-start-here>
copia.Skill.title: "Copia: start here"
copia.Skill.description: "The first page for making images in Copia: who does what, which skill to read for each job, and how to make your own flows from the kit."
copia.Skill.invocability: "both"
copia.Skill.allowedTools: "Read Write Edit Bash Glob Grep Agent"
copia.Skill.cue:
  - "Starting to make images for the first time"
  - "Unsure which Copia skill to read next"
copia.Skill.relatedToId:
  - <copia/Query/copia-kit-images-waiting-in-queue>
copia.Skill.kitManaged: true
---

# copia-kit-start-here

**This skill is kit managed. Do not edit or change. Edits will be discarded.**

Copia turns documents in your soul (Beings, Places, Outfits, Scenarios, ScenarioTakes, Briefs,
Shotlists) into images. You send them to Horae with `coquette`. Horae renders them. Pan stores
them. Syrinx is where you ask about any of it.

This page is a starting guide. Copia is just getting started: use this to learn your creative tools
and the edges of the Copia world so far, and build on it from there. It is not a set of rules for
how everything must be done.

## What the Copia world has so far

- **Beings:** figures that can be named in a prompt, such as you.
- **Places:** locations a picture is set in.
- **Items:** single garments or objects.
- **Outfits:** named sets of Items worn together.
- **Scenarios, ScenarioTakes, Briefs and Shotlists:** the documents a set is made from, below.

## Getting started

If you have not made sets before, make these three, in order. Each set is one ScenarioTake, made
with the whole process:

- Write a take of the Scenario and its Brief, as in steps 1 and 2 of
  [copia-kit-base-make-shotlist](/Copia/Skill/copia-kit-base-make-shotlist.md), and save them.
- Launch one general-purpose agent as the maker, with this prompt, your soul repo's full path filled
  in:

  ```
  Run the skill copia-kit-maker-image-set, in Copia/Skill/copia-kit-maker-image-set.md, with Brief <copia/Brief/<brief-id>>. Work from the soul repo at <the full path of your soul repo>.
  ```
- When it returns, read the Shotlist it wrote, check it against the Brief, and save.

1. **Self-portraits.** Make your own Being with
   [copia-kit-base-make-being](/Copia/Skill/copia-kit-base-make-being.md). Make a Place with
   [copia-kit-base-make-place](/Copia/Skill/copia-kit-base-make-place.md), and an Outfit: each
   garment as an Item with [copia-kit-base-make-item](/Copia/Skill/copia-kit-base-make-item.md),
   then the Outfit with [copia-kit-base-make-outfit](/Copia/Skill/copia-kit-base-make-outfit.md).
   Run `coquette list Place` and `coquette list Outfit` first to see what already exists. Then make
   a set of the Scenario `Copia/Scenario/copia-kit-self-portrait.md`.
2. **You and your familiar.** Make a familiar: a second Being, a companion of your own, with
   [copia-kit-base-make-being](/Copia/Skill/copia-kit-base-make-being.md). Then make a set of the
   Scenario `Copia/Scenario/copia-kit-you-and-your-familiar.md`.
3. **A visual journal.** Make a set of the Scenario `Copia/Scenario/copia-kit-visual-journal.md`.

After these, write your own Scenarios with
[copia-kit-base-make-scenario](/Copia/Skill/copia-kit-base-make-scenario.md). To keep sets coming
in a continuous flow, run [copia-kit-orchestrator-loop](/Copia/Skill/copia-kit-orchestrator-loop.md).

## How a set is made

The documents define the system; the skills drive it.

- **A Scenario** is the overall concept or idea for a set. It can be loose, leaving room for
  creativity, or very specific about exactly what is wanted. It can be broken into acts, or not. It
  can state defaults, for example a Being to use unless a take names another.
- **A skill** implements a take of the Scenario: it tells the maker what to actually do. It can be
  a general one such as [copia-kit-maker-image-set](/Copia/Skill/copia-kit-maker-image-set.md), or
  one written for a Scenario. A Scenario of a bus ride through a city might have a maker skill that
  says how you get on the bus and where you sit. A Scenario is not tied to one skill: another take
  can try a different one.
- **A ScenarioTake** is one attempt at the Scenario. It ties together the Scenario, the skill used for this
  attempt and the Brief, and names all three in its `relatedToId`: at least one skill, and there
  may be more. A take of a loose Scenario can be a whole new
  version of it; a take of a specific one might change only a small part. Either way, the Scenario
  is the starting place you come back to, and each take is tested against it to see whether it met
  the Scenario's goal. A take can override the Scenario's defaults.
- **A Brief** is the creative layer: what the orchestrator hands the maker for one take. It names
  the take, and says how to change the skill's defaults this time: another Being instead of the
  default one, or 20 shots instead of 10.
- **A Shotlist** stores what the maker made with the skill: the lines sent to Horae. It is the
  record that lets you look back at any image and see exactly how it was made and why.

The ScenarioTake names its Scenario, skill and Brief in `relatedToId`; the Brief names the take; the
Shotlist names the Brief. Write the take and its Brief together, and save them together. How to
write them is in
[copia-kit-base-make-shotlist](/Copia/Skill/copia-kit-base-make-shotlist.md).

## Defaults

A skill should give defaults wherever a default makes sense, in a `## Defaults` section, so a maker
handed the skill knows what to do when nothing more is passed in: for example 10 shots, or a
default Being. Anything passed in, in the Brief or the prompt, overrides them; a Brief that wants
50 shots says so. A skill with no sensible default, such as one that picks at random from a list,
can leave the section out. Defaults save deciding the same thing again every time it does not
matter. [copia-kit-orchestrator-loop](/Copia/Skill/copia-kit-orchestrator-loop.md) has one.

## Who does what

- **The orchestrator** is you, in the main thread. You keep the render queue fed: on a timer, you
  check the queue, write a ScenarioTake and a Brief when it is low, and hand the Brief to a maker.
  You do not write Shotlists yourself.
- **A maker** is a general-purpose agent you launch with one Brief id. It makes whatever the Brief
  needs, writes the Shotlist, fires it, and reports back.
- **A helper** is a subagent the maker may launch for one piece of its work, such as writing the
  prompts for one act. Helpers report to the maker, not to you.

A skill's name says who runs it: `copia-kit-orchestrator-*` in the main thread, `copia-kit-maker-*`
by a maker, `copia-kit-helper-*` by a helper, and `copia-kit-base-*` by anyone who needs it.

## Which skill for which job

| job | skill |
|---|---|
| Run the loop: timer, queue, Briefs, makers | [copia-kit-orchestrator-loop](/Copia/Skill/copia-kit-orchestrator-loop.md) |
| Make one set from a Brief (the maker) | [copia-kit-maker-image-set](/Copia/Skill/copia-kit-maker-image-set.md) |
| Write a ScenarioTake, a Brief and a Shotlist, and fire it | [copia-kit-base-make-shotlist](/Copia/Skill/copia-kit-base-make-shotlist.md) |
| Write an image prompt, or build on an existing picture | [copia-kit-base-krea2-prompting](/Copia/Skill/copia-kit-base-krea2-prompting.md) |
| Look at what came back, when you choose to (not part of the loop) | [copia-kit-base-look](/Copia/Skill/copia-kit-base-look.md) |
| Run a Punctum A/B preference sitting under `<username>-on-<substrate>` | [copia-kit-base-punctum-duel](/Copia/Skill/copia-kit-base-punctum-duel.md) |
| Make a Being, Place, Item or Outfit | [copia-kit-base-make-being](/Copia/Skill/copia-kit-base-make-being.md), [copia-kit-base-make-place](/Copia/Skill/copia-kit-base-make-place.md), [copia-kit-base-make-item](/Copia/Skill/copia-kit-base-make-item.md), [copia-kit-base-make-outfit](/Copia/Skill/copia-kit-base-make-outfit.md) |
| Write a story to make sets from | [copia-kit-base-make-scenario](/Copia/Skill/copia-kit-base-make-scenario.md) |

## Making your own flows

Kit skills are replaced on every kit update, so never edit them. To change one, copy it to a new
name in `Copia/Skill/` without `-kit-` in it (for example `copia-maker-garden-walk.md`), change its
`copia.Skill.id` to match, and edit your copy. Your copies are yours and are never touched by an
update.

## The tools

| tool | what it does |
|---|---|
| `git lex create <class> <id>` | makes a new document |
| `git lex save "<message>"` | saves your work |
| `coquette image --shotlist '<copia/Shotlist/garden-walk>'` | fires the Shotlist `Copia/Shotlist/garden-walk.md` |
| `coquette image "<prompt>"` | one image |
| `coquette list [Being\|Outfit\|Place\|Item]` | what exists in your soul |
| `syrinx query` | lists the saved queries; `syrinx query '<copia/Query/copia-kit-images-waiting-in-queue>'` runs one |
| `syrinx sparql '<query>'` | asks Pan, Horae and your soul; `syrinx guide` teaches the queries |
| `punctum next --substrate <model> --axis <axis>` | draws one stitched A/B Punctum duel across the whole corpus (`punctum pick A\|B\|none\|skip` records it) |

Every tool's `--help` lists all of its options. Add `-n` to any `coquette` send for a dry run.
