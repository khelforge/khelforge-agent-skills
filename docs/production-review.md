# Reconcile a film before changing it

Use the private project as the working directory. Keep the reviewed repository in a separate, clean checkout. Use one revision for the installed instructions, workshops and helper scripts. An installation containing only SKILL.md can run the manual procedure below.

## Pick the right evidence

| Question | Evidence | What remains to check |
| --- | --- | --- |
| What should happen? | Approved master, decisions, camera, sound and performance records | Director alternatives and unapproved changes |
| What is in the edit? | Timeline or edit list independently exported from the actual cut | Split, renamed or merged units, holds and credit boundaries |
| What was recorded? | Source takes, sample boundaries, speaker and take IDs | Pronunciation, timing, lips, listener and permission |
| What reached the audience? | Decoded exports, stems, captions and complete playback in each language | Comprehension and approval for the exact version |

Keep comparisons private. Use zero-based delivery frames with exclusive ends. Count a held drawing once for drawing work and for its full duration in the edit. Convert inclusive source ranges once, respecting the source origin. Include all credits in the duration. Do not generate an observed edit list from the plan or populate missing take records with estimates.

## Run a document check

The optional [plan checker](../scripts/check_production_plan.py) reads two UTF-8 Markdown books and a CSV ledger. It uses the standard library, reports counts and the first failure, and writes no files. Set the paths to the actual books and the approved timing. The sample below represents four seconds of synthetic material.

```bash
python3 -B "$TOOLS/scripts/check_production_plan.py" \
  --master "$PRIVATE/master.md" --director "$PRIVATE/direction.md" \
  --ledger "$PRIVATE/performance.csv" --languages en es --fps 24 --frames 96
```

This adapter supports whole seconds, integer delivery rates, two languages in the supplied order and literal pipe-delimited Markdown rows. Keep other formats intact. Compare them manually or make a reviewed temporary conversion that retains a link to each source row. Do not round a fractional rate, change an intended cut or discard a direction to make an example pass.

Both books carry the same camera rows in order, under a heading separate from Motion or Sound. The master also has a Credits heading if the story ends before delivery.

```markdown
### Camera
| `01_010` | 00:00–00:03 | 0–72 | 35 | Hold the window |
### Credits
| 00:03–00:04 | Credit card |
```

The director book adds one motion and one sound row per shot under the indicated headings, and one row per cue in a separate rehearsal table. Use a two-digit or longer scene prefix and a three-digit or longer shot number. Cue suffixes may be numeric or uppercase letters. Rehearsal rows include the role immediately after the quoted cue ID.

```markdown
### Motion 01
| `01_010` | 00:00–00:03 | Contact | The latch catches |
### Sound 01
| `01_010` | 00:00–00:03 | Room | Wind falls away |
### Read 01
| `01.A` Friend | Come in. | Entra. | Whisper |
```

```csv
Token_ID,Scene,Cue,Language,Role,Ordinal,Script_token,Kind,Take_ID,Sample_rate_Hz,Sample_in,Sample_out_exclusive
a,S01,T01.A,en,Friend,1,Come,Word,,,,
b,S01,T01.A,en,Friend,2,in.,Word,,,,
c,S01,T01.A,es,Friend,1,Entra.,Word,,,,
```

Token IDs must be unique. Ordinals restart at one for each language and cue. Words and written pause tokens are compared with the rehearsal text in order, allowing whitespace differences. The script checks the two camera tables and compares the director's two rehearsal columns to the ledger. Independently compare the approved screenplay, names on props, subtitles and spoken takes. Identical omissions across all inputs require an independent source to detect.

Leave unrecorded timing fields blank. Partial timings fail. With `--require-timings` all rows must identify a take, positive sample rate and increasing, non-overlapping sample ranges within that language and take. Use take-local sample indices. This establishes only that metadata was supplied consistently. Check actual sample lengths and speech by decoding the source.

## Resolve an edit mismatch

If the real timeline supplies independent evidence, add `--edit "$PRIVATE/edit.csv"`. Each unique edit unit must fit one planned interval. A shot may split across consecutive rows. Use `CREDITS` for the final credit span. Represent a merged clip as measured subdivisions only when the source supports those internal boundaries. Otherwise record the conflict.

```csv
edit_id,plan_id,in_frame,out_frame
a,01_010,0,30
b,01_010,30,72
c,CREDITS,72,96
```

The example contains one story shot, two story edit units and one credit unit. Removing the middle row creates a gap. Without an edit list the program reports the edit as unverified. With an edit list it compares ranges only. Retain a manual mapping of renamed IDs. A changed story beat requires a decision from the owner, even when total duration is unchanged.

## Carry repairs into the actual film

1. Log the first affected frame, visible symptom, what enters from the preceding shot and what must remain true after the edit. Check adjacent cuts and all other uses of the same source.
2. Run the [cast comparison](cast-continuity.md) against an independently collected scene inventory. Check grip, contact, weight transfer, collisions and silhouettes with the [animation exercises](animation.md) and [Blender contact probe](film-production-tools.md#inspect-a-moving-grip-in-blender). Probe results cover only sampled geometry.
3. Compare [isolated stems](sound-review.md) with the final mix. A voice can mask missing room tone. A specified score stop may still have natural ambience. Require digital zero only in designated silent intervals.
4. Run the [decoded export check](asset-tools.md#check-the-delivered-file) on each supported language file. Test action and speech together in real time. Record exact coverage of automated, visual, listening and fluent language review.
5. Keep the original, candidate, per-language changes, failed tests and rollback paths separate. Record pending decisions in the private checkpoint. A reviewed preview never changes the final render or release authorization.
