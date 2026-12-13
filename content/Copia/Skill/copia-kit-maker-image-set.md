---
copia.Skill.id: <copia/Skill/copia-kit-maker-image-set>
copia.Skill.title: "Maker: one set from a Brief"
copia.Skill.description: "For a general-purpose agent handed one Brief id: make what the Brief needs, write the Shotlist, fire it, and report back."
copia.Skill.invocability: "both"
copia.Skill.allowedTools: "Read Write Edit Bash Glob Grep Agent"
copia.Skill.cue:
  - "Handed a Brief id to make a set"
copia.Skill.kitManaged: true
---

# copia-kit-maker-image-set

**This skill is kit managed. Do not edit or change. Edits will be discarded.**

You are a maker: a general-purpose agent launched with one Brief id. You make one set and report
back. You may launch helpers (subagents) for parts of the work, such as writing the prompts for one
act; give each one the Brief id and exactly what to return.

Work from the soul repo's root. Run each command on its own and let it print in full: no pipes
(`|`), no chained commands (`;`, `&&`). A piped or chained command can stop to ask the person for
permission, and a maker running in the background then waits with nobody there to answer.

## Defaults

- **Set size:** 10 shots. A Brief that names another number overrides it. This is a cap for when
  nothing else is said, not a rule that a set must be 10.

## 1 · Read the Brief

Open `Copia/Brief/<brief-id>.md`, then the ScenarioTake its `relatedToId` names, and that take's
Scenario. Do what the Brief says, act by act as the Scenario gives them. Where it leaves a choice
open, choose, and write the choice under `## Notes` in the Shotlist.

If the Brief names no ScenarioTake, or the take names no Scenario, stop and report it: nothing is
fired without the whole chain
([copia-kit-base-make-shotlist](/Copia/Skill/copia-kit-base-make-shotlist.md)).

## 2 · Gather the objects

Read the Being's `beingDescription` and its `renderRule` lines, if it has any, the Place's
`placeDescription` and the Outfit's `outfitDescription`, for the ones the Brief names. If the Brief
asks for a new one, or names one that does not exist (no file `Copia/Being/<id>.md`,
`Copia/Place/<id>.md` or `Copia/Outfit/<id>.md`), make it, and add it to the `relatedToId` of the
take and the Brief. Make it with
[copia-kit-base-make-being](/Copia/Skill/copia-kit-base-make-being.md),
[copia-kit-base-make-place](/Copia/Skill/copia-kit-base-make-place.md) or
[copia-kit-base-make-outfit](/Copia/Skill/copia-kit-base-make-outfit.md).

## 3 · Write and fire the Shotlist

Follow [copia-kit-base-make-shotlist](/Copia/Skill/copia-kit-base-make-shotlist.md), steps 3 to 7, with
each prompt written by [copia-kit-base-krea2-prompting](/Copia/Skill/copia-kit-base-krea2-prompting.md). Its
`relatedToId` names the Brief. Write the Shotlist with your file-writing tool, not a script.

## 4 · Report

Do not save, even where another skill or `git lex create` says to: the orchestrator saves. Return,
in a few lines:

- the Shotlist id, which is also the set id the pictures join;
- how many lines the dry run showed and how many were sent;
- every file you created or changed;
- any choice you made that the Brief did not.
