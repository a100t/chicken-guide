# CHICKEN Scheme 6.1.0 · Syntax & standard library

**[Download the offline trainer](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v2.html)** · [726-page PDF](chicken-v2.pdf) · [Practice kit](https://github.com/a100t/chicken-guide/raw/refs/heads/main/chicken-v2-examples.zip) · [Typst source](chicken-v2.typ)

**chicken-v2** · Repair a line in its full expression. See earlier bindings, follow symbol links to the precise form and distinguish repeated terms in the index.

Open the downloaded HTML or `index.html` in a modern browser. **Syntax** shows five forms per topic. **Drills** opens the exercises without revealing the answers. Next keeps the same mode. No JavaScript or internet connection is needed.

[Syntax](chicken-v2.pdf#page=2) · [Drills](chicken-v2.pdf#page=145) · [Imports](chicken-v2.pdf#page=320) · [Symbols](chicken-v2.pdf#page=289) · [A–Z](chicken-v2.pdf#page=298)

```scheme
(import (scheme base) (chicken base))
(define xs '(2 3))
(assert (equal? `(1 ,xs)  '(1 (2 3))))
(assert (equal? `(1 ,@xs) '(1 2 3)))
```

Comma inserts one value. Comma-at splices its elements. [See the forms](chicken-v2.pdf#page=41) · [Predict both results](chicken-v2.pdf#page=641) · [Write both spellings](chicken-v2.pdf#page=706)

## Syntax index

| Sheets | Topic |
|---|---|
| 01–06 | [Reading & writing forms](chicken-v2.pdf#page=13) |
| 07–12 | [Scope & bindings](chicken-v2.pdf#page=19) |
| 13–18 | [Truth & choice](chicken-v2.pdf#page=25) |
| 19–24 | [Procedures & arguments](chicken-v2.pdf#page=31) |
| 25–30 | [Pairs, lists & quotation](chicken-v2.pdf#page=37) |
| 31–36 | [Recursion & traversal](chicken-v2.pdf#page=43) |
| 37–42 | [Closures & multiple values](chicken-v2.pdf#page=49) |
| 43–48 | [Arithmetic & comparison](chicken-v2.pdf#page=55) |
| 49–54 | [Text, vectors & bytes](chicken-v2.pdf#page=61) |
| 55–60 | [Ports & exceptions](chicken-v2.pdf#page=67) |
| 61–66 | [Records & deferred work](chicken-v2.pdf#page=73) |
| 67–72 | [Patterns & expansion](chicken-v2.pdf#page=79) |
| 73–78 | [Imports & modules](chicken-v2.pdf#page=85) |
| 79–84 | [CHICKEN shorthand](chicken-v2.pdf#page=91) |
| 85–90 | [Lists & vectors](chicken-v2.pdf#page=97) |
| 91–96 | [Characters & strings](chicken-v2.pdf#page=103) |
| 97–102 | [Numbers & bits](chicken-v2.pdf#page=109) |
| 103–108 | [CHICKEN text & formatting](chicken-v2.pdf#page=115) |
| 109–114 | [Ordering, names & properties](chicken-v2.pdf#page=121) |
| 115–120 | [Regular expressions & input](chicken-v2.pdf#page=127) |
| 121–126 | [Ports, conditions & evaluation](chicken-v2.pdf#page=133) |
| 127–132 | [Bytes & homogeneous vectors](chicken-v2.pdf#page=139) |

## Drill index

[Gaps](chicken-v2.pdf#page=157) · [Lines](chicken-v2.pdf#page=372) · [Results](chicken-v2.pdf#page=324) · [Repairs](chicken-v2.pdf#page=504) · [Mixed](chicken-v2.pdf#page=530) · [Blocks](chicken-v2.pdf#page=579) · [Pairs](chicken-v2.pdf#page=628) · [Spell](chicken-v2.pdf#page=693) · [Shuffle](chicken-v2.pdf#page=726)

- **Gaps** asks for the marked tokens. **Lines** asks for the entire target line without its leading spaces. **Results** asks for the last expression in each equality check, including quotes where needed.
- **Repairs** shows the complete faulty form. Enter only the indicated line. **Mixed** has 48 independent rounds. **Blocks** checks complete definitions with indentation. **Pairs** and **Spell** use the same contrast in opposite directions.
- For the command-line trainer, extract the ZIP and run `csi -n -q -b recall.scm` with CHICKEN 6.1. Enter `all 10`, `exam 20` or `review`. The kit README has the commands. Check `csi -version` if more than one CHICKEN is installed.

132 sheets · 660 forms · 97 checked rejections · 240 library checks · 24 blocks · 32 pairs · 2,049 cards.

The examples target CHICKEN 6.1.0 and its included modules. Each sheet starts in a fresh process. `!` on a procedure name often signals mutation; it is not an instruction to the compiler. Match the model spelling in the trainer or run another valid solution in the kit.

[Local CHICKEN setup, authoring and checks](CONTEXT.md)

## Editions

- [chicken-v2](chicken-v2.pdf) · [HTML](chicken-v2.html) · [ZIP](chicken-v2-examples.zip) · [Typst](chicken-v2.typ) · Repair a line in its full expression. See earlier bindings, follow symbol links to the precise form and distinguish repeated terms in the index.
- [chicken-v1](chicken-v1.pdf) · [HTML](chicken-v1.html) · [ZIP](chicken-v1-examples.zip) · [Typst](chicken-v1.typ) · Five forms per sheet with bidirectional syntax pairs, executable checks and local recall.
