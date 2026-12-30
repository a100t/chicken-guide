# CHICKEN Scheme 6.1.0 · Syntax trainer

The reference and drill structure follows the local Nim v24 pocket edition. The aim is fluent production of Scheme forms from memory. Keep one visible contrast per example. Put the code first and trace the rule with a substitution, intermediate value or short comparison. A sheet is a fresh program with five successive forms, not five separate REPL sessions.

## Running the practice files

For the PDF and the offline HTML, just open the file. For the `.scm` practice files, install [CHICKEN 6.1.0](https://www.call-cc.org/) and run the commands below from the **extracted ZIP root**. Check that `csi` names CHICKEN 6.1 rather than an older installation or Microsoft's C# interpreter.

```powershell
csi -version
csi -n -q -b answer/s01.scm
csi -n -q -b recall.scm
```

The first sheet is silent on success. At the trainer prompt, `gap 5 1` selects the five blanks on sheet 1. Use `:context` to see earlier forms, `:show` to reveal an answer and `:quit` to stop. Reopen the trainer and enter `review` for the missed cards.

## Source format

- The numbered text files in `authoring/` each contain a chapter of six `@@` sheets. Each header has a title, five index keys separated by ` · ` and optionally a library import set. Separate fields with ` | `.
- A language form is `code | prompt | rule`. Mark one span with `«…»`, keep leading indentation outside the marks and use `↵` to break a code line. Use paired backticks for inline code in the rule. Optional `= expression` checks the final state. An `!3 | replacement | reason` entry substitutes the marked span in the third form. The altered script must fail on its own under CHICKEN, even with assertions removed.
- A library form adds `| expression | expected` after the rule. The shorter spelling `procedure operands | expected | prompt | rule` generates one definition and check, binding `a` through `e` by position. For a mutation use `:a code | expected | prompt | rule` to observe `a` after the write. Check only deterministic values. Every Results gap takes a Scheme expression, including quotes when needed.
- `marks.txt` and `mix.txt` point into these examples by `sheet.form`. Keep every mixed target unique. Keep the reference and drill directories separate.
- `blocks.txt` gives a prompt, model definition and checks. `pairs.txt` marks one change with `«left¦right»` and specifies the expression to inspect after `=>`. The two alternatives must have different, repeatable results and each runs in a fresh local scope.
- `rewrite.txt` pairs two expressions that yield the same checked result. Each spelling has its own production cue. The two directions belong to separate rounds. Check the examples on the stated inputs; a matching result need not imply equivalent behavior for every input.
- The CLI reads the generated Scheme data deck without evaluating it. Its saved file contains missed IDs, not submitted text. Keep IDs stable or change the edition in `forms.py` when replacing or reordering cards.

## Rebuild from the guide directory

Use Python 3.11+, Pygments and the `typst` Python package (0.15.2 for this edition). The layout uses Ubuntu Mono and Ubuntu Sans, with Ubuntu or Segoe UI as fallbacks. The standalone `.typ` file also works independently in Typst. The audit additionally uses PyMuPDF, Playwright and Chrome. To use bundled Chromium set `BROWSER_CHANNEL` to `chromium`.

```powershell
python -X utf8 authoring/check.py
python -X utf8 authoring/build.py
python -X utf8 authoring/audit.py
```

`check.py` runs all accepted sheets plus the deliberate failures. `build.py` produces both HTML files, the ZIP, README, standalone Typst and PDF. `audit.py kit` runs the five packaged check groups and local trainer sessions in a temporary directory. `audit.py book` checks page boundaries, links, forms and assertions. `audit.py site` checks anchors, card keys, embedded ZIP and mode navigation in a narrow offline browser with page scripts disabled.
