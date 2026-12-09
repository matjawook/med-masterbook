---
name: rc-yama-merge
description: Merge an RC yama (study-group summary PDF) into a subject masterbook HTML by hand — read the yama, decide per point dup/new/conflict, blend new points into the right table cells (sub-tables where list-like), keep ♥ marks, yama wins conflicts. Use whenever the user sends an RC야마 / 야마 PDF to reflect, or asks to redo/clean a yama merge.
---

# RC 야마 병합 (DEC-022, DEC-023)

Approved by the user on 2026-12-10 after 부인과·산과 (commits 2618ef0 and the table pass).
Quality bar: read and understand the yama, put each point where it belongs, and blend it into the
existing sentences so nothing looks "added". Auto-similarity placement was rejected (DEC-021 → DEC-022).

## Model split
- **Step 1–3 (reading)**: delegate to the `yama-reader` subagent (`.claude/agents/yama-reader.md`, model sonnet)
  via the Agent tool, one subject per agent. It writes `brief_<subject>.md` in the scratchpad.
- **Step 4–7 (writing)**: the main model (Opus) reviews the brief against the PDF where unsure, writes the spec, applies, verifies.
- Sonnet alone may run the whole skill if Opus is unavailable; follow every rule below unchanged.

## Tools (`tools/rc_yama/`)
| tool | use |
|---|---|
| `yama_dump.py <pdf> [out] [--pages a-b]` | PDF → text, `[[red]]`, `{{blue}}`, ♥ kept, footnote numbers stripped, `(각주)` = professor comment |
| `rowgrep.py <html> <regex>...` | find outer table rows (skips quiz/qo tables, mnemonics) |
| `cellhtml.py <html> <anchor>...` | exact cell HTML + table header + match count (anchor must be unique) |
| `rowctx.py <html> <raw substring>...` | raw HTML of neighbouring rows |
| `apply_spec.py <html> <spec.py> [--dry]` | apply an edit spec; writes nothing if any edit fails |
| `specs/` | the specs used for 부인과·산과, as worked examples |

Run everything with `python -X utf8` (cp949 console otherwise).

## Spec format (`EDITS = [dict(...), ...]`)
`sec` = section id (`sec-w11`), `a` = anchor text inside the target cell (spaces ignored, must match exactly one deepest td/th; mnemonic 🐴 text excluded; use `exact=True` for whole-cell match).
| op | effect |
|---|---|
| `rep` (default) | `old`→`new` inside the cell (lists allowed). Include `<strong>` tags in `old` if present; `>` is `&gt;` |
| `app` | append `' ' + new` to the cell |
| `set` | replace cell content (keeps `.mly-inl` mnemonic divs) |
| `sub` | replace cell content with a sub-table: `new=[('key','value'), ...]`; adds `has-sub-tbl` class |
| `cut` | delete from `old` marker to end of cell (and trailing `<br/>`) |
| `row` | insert `new` (`<tr>…</tr>`) after the anchor's outer row |
| `tr` | replace the anchor's outer row with `new` (refuses rows that contain mnemonics) |
`SUB(('k','v'), ...)` is available inside spec files to build sub-table HTML for `row`/`tr`.
Plain `♥` runs in `new` become `<span class="rc-h">♥</span>` automatically.

## Procedure
1. `git pull`. Read STATE.md and shared/DECISIONS.md (DEC-009, DEC-022, DEC-023).
2. Dump the yama; read it in chapter order. Note ♥ counts and red/blue.
3. For each point: locate the host row (rowgrep/cellhtml) by **meaning**; classify DUP / NEW / CONFLICT / SKIP
   (the yama-reader brief does this).
4. Write the spec, by chapter:
   - DUP → only add the missing ♥ in front of the matching phrase (`rep`).
   - NEW → rewrite the cell sentence so the point reads as part of it (`rep`/`set`), or `app` a short clause. Do not add a separate box, color bar, label like "RC", or footnote number.
   - Overlap with existing wording → merge into one phrase; never leave the same fact twice in a row
     (check sibling columns too, e.g. diagnostic value vs clinical-feature column).
   - CONFLICT → yama wins; if textbook/PPT differ, keep both as `(PPT) … (교과서: …)`.
   - **List-like content (3+ parallel items: causes, sites, criteria, stages, A-vs-B comparisons) → sub-table** (`op='sub'`, or `tr`/`row` with `SUB`). Comparisons get parallel rows with the same keys (e.g. 울혈 / 젖샘관 막힘 / 유방염 each with 양상·발열·처치). Keys short (≤ ~8 chars), ♥ may go on the key.
   - A point that is a different topic from its host cell (e.g. 산후요실금 inside a prescription cell) → its own row in the right table.
   - Every ♥/important point in the yama must end up on the page, in chapter order.
5. `apply_spec.py ... --dry` until `fails 0`, then apply. Fix anchors that report `x0`/`x2`.
6. Check: `python -X utf8 verify.py` → 19/19 PASS; counts of `class="qo"`, `mly-inl`/`inline-mly`, rx index unchanged; inline scripts pass `node --check`; `rc-add` count 0.
7. STATE.md top line, DECISIONS row if a new rule, commit (English) and `git push origin main`.

## Never
- Footnote numbers like `51)` in page text; exam option fragments as content; new emoji (only 🐴 mnemonics exist).
- Hanja without reading (`漢字(한자)`), except exam stems/options (`.quiz-stem`, `.quiz-opt`, `td.qo`).
- Touching STORE_KEY, quiz/qo tables, mnemonic lines, `rxsummary`/`rxindex`.
