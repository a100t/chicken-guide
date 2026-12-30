# CHICKEN Scheme 6.1.0 · Syntax & standard library

**[Download the offline trainer](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v4.html)** · [815-page PDF](chicken-v4.pdf) · [Practice kit](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v4-examples.zip) · [Typst source](chicken-v4.typ)

**chicken-v4** · Rewrite 24 expressions in both directions. Keep the result, change the syntax and compare the two working forms.

Open the downloaded HTML or `index.html` in a modern browser. **Syntax** shows five forms per topic. **Drills** opens the exercises without revealing the answers. Next keeps the same mode. No JavaScript or internet connection is needed.

[Syntax](chicken-v4.pdf#page=2) · [Drills](chicken-v4.pdf#page=158) · [Imports](chicken-v4.pdf#page=349) · [Symbols](chicken-v4.pdf#page=315) · [A–Z](chicken-v4.pdf#page=325)

```scheme
(import (scheme base) (chicken base))
(define xs '(2 3))
(assert (equal? `(1 ,xs)  '(1 (2 3))))
(assert (equal? `(1 ,@xs) '(1 2 3)))
```

Comma inserts one value. Comma-at splices its elements. [See the forms](chicken-v4.pdf#page=42) · [Predict both results](chicken-v4.pdf#page=699) · [Write both spellings](chicken-v4.pdf#page=772)

## Syntax index

| Sheets | Topic |
|---|---|
| 01–06 | [Reading & writing forms](chicken-v4.pdf#page=14) |
| 07–12 | [Scope & bindings](chicken-v4.pdf#page=20) |
| 13–18 | [Truth & choice](chicken-v4.pdf#page=26) |
| 19–24 | [Procedures & arguments](chicken-v4.pdf#page=32) |
| 25–30 | [Pairs, lists & quotation](chicken-v4.pdf#page=38) |
| 31–36 | [Recursion & traversal](chicken-v4.pdf#page=44) |
| 37–42 | [Closures & multiple values](chicken-v4.pdf#page=50) |
| 43–48 | [Arithmetic & comparison](chicken-v4.pdf#page=56) |
| 49–54 | [Text, vectors & bytes](chicken-v4.pdf#page=62) |
| 55–60 | [Ports & exceptions](chicken-v4.pdf#page=68) |
| 61–66 | [Records & deferred work](chicken-v4.pdf#page=74) |
| 67–72 | [Patterns & expansion](chicken-v4.pdf#page=80) |
| 73–78 | [Imports & modules](chicken-v4.pdf#page=86) |
| 79–84 | [CHICKEN shorthand](chicken-v4.pdf#page=92) |
| 85–90 | [Lists & vectors](chicken-v4.pdf#page=98) |
| 91–96 | [Characters & strings](chicken-v4.pdf#page=104) |
| 97–102 | [Numbers & bits](chicken-v4.pdf#page=110) |
| 103–108 | [CHICKEN text & formatting](chicken-v4.pdf#page=116) |
| 109–114 | [Ordering, names & properties](chicken-v4.pdf#page=122) |
| 115–120 | [Regular expressions & input](chicken-v4.pdf#page=128) |
| 121–126 | [Ports, conditions & evaluation](chicken-v4.pdf#page=134) |
| 127–132 | [Bytes & homogeneous vectors](chicken-v4.pdf#page=140) |
| 133–138 | [CHICKEN binding & expansion](chicken-v4.pdf#page=146) |
| 139–144 | [CHICKEN base procedures](chicken-v4.pdf#page=152) |

## Drill index

[Gaps](chicken-v4.pdf#page=171) · [Lines](chicken-v4.pdf#page=408) · [Results](chicken-v4.pdf#page=354) · [Repairs](chicken-v4.pdf#page=552) · [Mixed](chicken-v4.pdf#page=580) · [Blocks](chicken-v4.pdf#page=633) · [Pairs](chicken-v4.pdf#page=686) · [Spell](chicken-v4.pdf#page=759) · [Rewrite](chicken-v4.pdf#page=796) · [Shuffle](chicken-v4.pdf#page=815)

- **Rewrite** asks you to preserve a result while changing the syntax. For example, turn `(let ((x 4)) (* x x))` into an immediately applied `lambda`. [Try round 2](chicken-v4.pdf#page=798) · [Try the reverse](chicken-v4.pdf#page=804) · `rewrite 4` in the local trainer.
- **Gaps** asks for the marked tokens. **Lines** asks for the entire target line without its leading spaces. **Results** asks for the last expression in each equality check, including quotes where needed.
- **Repairs** shows the complete faulty form. Enter only the indicated line. **Mixed** has 52 independent rounds. **Blocks** checks complete definitions with indentation. **Pairs** and **Spell** use the same contrast in opposite directions.
- For the command-line trainer, extract the ZIP and run `csi -n -q -b recall.scm` with CHICKEN 6.1. Enter `all 10`, `exam 20` or `review`. The kit README has the commands. Check `csi -version` if more than one CHICKEN is installed.

144 sheets · 720 forms · 105 checked rejections · 270 library checks · 26 blocks · 36 pairs · 2,293 cards.

The examples target CHICKEN 6.1.0 and its included modules. Each sheet starts in a fresh process. `!` on a procedure name often signals mutation; it is not an instruction to the compiler. Match the model spelling in the trainer or run another valid solution in the kit.

[Local CHICKEN setup, authoring and checks](CONTEXT.md)

## Editions

- [chicken-v4](chicken-v4.pdf) · [HTML](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v4.html) · [ZIP](chicken-v4-examples.zip) · [Typst](chicken-v4.typ) · Rewrite 24 expressions in both directions. Keep the result, change the syntax and compare the two working forms.
- [chicken-v3](chicken-v3.pdf) · [HTML](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v3.html) · [ZIP](chicken-v3-examples.zip) · [Typst](chicken-v3.typ) · Add 60 CHICKEN forms, including explicit and implicit renaming, recursive expressions, fold direction and 30 checked library results.
- [chicken-v2](chicken-v2.pdf) · [HTML](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v2.html) · [ZIP](chicken-v2-examples.zip) · [Typst](chicken-v2.typ) · Repair a line in its full expression. See earlier bindings, follow symbol links to the precise form and distinguish repeated terms in the index.
- [chicken-v1](chicken-v1.pdf) · [HTML](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v1.html) · [ZIP](chicken-v1-examples.zip) · [Typst](chicken-v1.typ) · Five forms per sheet with bidirectional syntax pairs, executable checks and local recall.
