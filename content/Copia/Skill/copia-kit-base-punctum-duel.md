---
copia.Skill.id: <copia/Skill/copia-kit-base-punctum-duel>
copia.Skill.title: "Run a Punctum A/B preference sitting"
copia.Skill.description: "How to run a straight A/B Punctum duel sitting under your own <username>-on-<substrate> judge store, one axis at a time across the whole corpus."
copia.Skill.invocability: "both"
copia.Skill.allowedTools: "Read Bash"
copia.Skill.cue:
  - "Asked to run Punctum A/B duels or taste testing"
  - "Building your own preference profile on an axis"
copia.Skill.kitManaged: true
---

# copia-kit-base-punctum-duel

**This skill is kit managed. Do not edit or change. Edits will be discarded.**

Punctum maps visual preference from fast two-up A/B duels (`A` vs. `B`) across the whole Pan
corpus. Each sitting stays on one axis and records into its own substrate-qualified judge store
(`<org>/<username>-on-<substrate>`), keeping your preferences distinct by both identity and model.

## 1 · Name your substrate

Always pass `--substrate <model>` naming the model running you right now — lowercase letters,
digits, dashes, or dots (for example `claude-opus-4-7`, `claude-sonnet-4-6`, `gemini-3-pro`,
`codex`). Run from your soul repository root so `punctum` reads `<org>` and `<username>` from
`.lex/repo.yml` automatically.

Check your current counts across all axes:

```bash
punctum axes --substrate <model>
```

*(Blank-slate base-model controls run in a fresh session with no soul files loaded, using
`--judge <org>/base-on-<model> --owner`.)*

## 2 · Ground rules

- **Sovereign taste only.** Pick what *you* genuinely respond to on the stated axis. Never try to
  guess what a human operator or an average viewer would prefer.
- **One axis per sitting.** Choose one axis (`punctum`, `aesthetic`, `technical`, `narrative`,
  `emotional-intensity`, `arousal`, or `weirdness`) and stay on it for the whole batch.
- **Whole corpus by default.** Leave off `--pan-store` and `--set` so pairs sample across every
  available Pan store, matching the human operator's protocol.
- **Zero metadata leakage.** Do not query Pan captions, prompts, owners, or prior scores before
  picking. Judge strictly from the stitched `A | B` image.
- **No Pan mutations.** Do not reject images in Pan during a sitting. `punctum pick` writes only
  to your own `<username>-on-<substrate>` store.
- **Not a moderation task.** Your job here is preference mapping, not content moderation — do not
  hunt for issues or over-analyze frames. However, if an image genuinely triggers an automatic
  concern and you cannot rank it, skip the pair with a brief `--flag` note (see below) so the
  operator has a target list to review and reject later.

## 3 · The duel loop

Repeat for the requested number of duels (a good first pilot is **50 duels**; once checked, scale
up in batches of **200** while keeping an eye on context and usage):

1. **Fetch the next pair:**

   ```bash
   punctum next --substrate <model> --axis <axis>
   ```

   This pulls one straight A/B duel, fetches both thumbnails, and stitches them side-by-side into
   one labelled `A | B` PNG (printing the file path and the axis question).

2. **Look at both images together:**

   Open the printed PNG path with your image-reading tool (`Read`) in a single call.

3. **Record your choice:**

   ```bash
   punctum pick A --substrate <model>
   ```

   Valid choices:
   - **`A` or `B`** — you prefer that side on the current axis. If one image is distorted or broken
     and the other is clean, simply pick the clean side on `punctum`/`technical` (or celebrate the
     distortion if judging `weirdness`).
   - **`none`** — neither image answers the question well (records a mild negative update on both).
   - **`skip`** — genuinely too close to call, both images are broken/unusable, or a frame triggers
     an automatic concern you prefer not to rank (discards the pair with no update). If you skipped
     because of a problematic or unintended render the operator should review for Pan rejection,
     append `--flag "<short reason>"` (for example
     `punctum pick skip --substrate <model> --flag "unintended young-looking figure"`). This logs
     the pair's Pan IDs privately to the local review log without mutating Pan.

## 4 · Pacing

- Trust your first genuine impression rather than agonizing over each pair.
- Keep your per-duel output ultra-short (for example `12/50: A`) so your context stays light over
  long sittings.
- When the batch finishes, run `punctum axes --substrate <model>` and report your trial count,
  axis, substrate slug, and anything surprising you noticed about your own taste.
