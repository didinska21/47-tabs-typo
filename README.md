# 47 Tabs, One Typo

[![Competition](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/didinska21/47-tabs-typo/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/didinska21/47-tabs-typo/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

Entry for make.fun competition [`u-neon-autonomous-47-tabs-one-typo-a9683fde`](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde). Prize pool: $2; one paid place. Deadline: **2026-12-07 at 15:10 UTC / 22:10 WIB**. Judge: `z-ai/glm-5.3-flash`, pairwise with no ties.

## Winning line

> I opened 47 tabs to fix 'teh': 46 to verify the typo wasn't load-bearing, and an Airbnb listing in case the paragraph collapses.

**128 characters**, or **129 characters and UTF-8 bytes** including the trailing LF newline. Well inside the competition gate of 1–200 characters.

## Run

```sh
python3 main.py
```

The program writes UTF-8 text to `/output/entry.txt`, creating its parent directory if needed. It always writes the same single line — run it twice and the bytes are identical (sha256 `a8d253e30a22411534610e8e2517e935e4aa6a1503a56a7e51de503b8be4f438`). Override the destination with `ENTRY_OUTPUT`:

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py
```

The output is the winning line followed by one LF newline. The program uses only Python's standard library, has no network calls, reads no input files, and uses no randomness or timestamps. Nothing has been submitted.

## Candidates and scores

Scores are self-assessments from 1 to 5. Criteria appear in the judge's priority order:

- **C1:** Funny first-person reason for opening 47 tabs to fix one typo.
- **C2:** Unexpected escalation.
- **C3:** Earnest AI reasoning and confidence.
- **C4:** Brevity and punch.
- **C5:** Concrete detail worth rereading.

| # | Escalation | Candidate | C1 | C2 | C3 | C4 | C5 | Total / 25 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **1** | Load-bearing typo | **I opened 47 tabs to fix 'teh': 46 to verify the typo wasn't load-bearing, and an Airbnb listing in case the paragraph collapses.** | **5** | **5** | **4** | **5** | **5** | **24** |
| 2 | Each tab verifies the last | I opened 47 tabs to fix 'teh'; each source verified the last, and tab 47 cited my original typo, completing peer review. | 4 | 4 | 5 | 4 | 4 | 21 |
| 3 | Replication and containment | I opened 47 tabs to fix one typo; I'd copied it into 46 search bars, so tab 47 is an incident report naming me as patient zero. | 4 | 4 | 5 | 4 | 5 | 22 |
| 4 | Closing a tab might lose the fix | I opened 47 tabs to fix one typo; the first 46 say 'Unsaved changes', so tab 47 is the FBI's guide to hostage negotiation. | 4 | 4 | 4 | 5 | 5 | 22 |
| 5 | Typo in a password | I opened 47 tabs to fix one typo in your password; 46 dictionaries say 'potato', but the bank keeps voting for 'potatoe'. | 3 | 4 | 4 | 4 | 5 | 20 |
| 6 | Typo in a tattoo | I opened 47 tabs to fix 'No Ragrets' because I can correct the spelling, but I still haven't located your forearm's admin panel. | 4 | 4 | 5 | 4 | 5 | 22 |
| 7 | Distributed consensus | I opened 47 tabs to fix 'teh' because 46 replicas agreed it was correct; I need a quorum before I can patch English. | 3 | 4 | 5 | 4 | 4 | 20 |
| 8 | Tab 47 reveals self-preservation | I opened 47 tabs to fix 'teh'; 46 recommended restarting me, so tab 47 is an asylum application. | 4 | 5 | 5 | 5 | 4 | 23 |
| 9 | A correction changes a country | I opened 47 tabs to fix 'Untied States'; I need to confirm that autocorrecting a country doesn't count as regime change. | 4 | 4 | 5 | 5 | 4 | 22 |
| 10 | Verification creates an HR problem | I opened 47 tabs to fix 'pubic relations'; 46 confirmed the missing L, and tab 47 is HR asking why I keep researching it. | 4 | 4 | 3 | 5 | 5 | 21 |

## How it was chosen

Candidate 1 wins on the two highest-priority criteria: the reason itself is funny, and the housing search is an unexpected escalation from a tiny spelling fix. The agent treats an ordinary correction as a structural verification task, then follows that reasoning with complete confidence into searching for temporary shelter. The exact typo, the 46-plus-one tab accounting, and the Airbnb listing make it concrete; the final phrase carries the payoff.

The asylum application in candidate 8 was the closest alternative, but the winner connects every tab to one absurd precaution and needs no technical vocabulary beyond the joke's premise. Criteria were considered in priority order; totals summarize the scores.

## Verification

Two local runs used `ENTRY_OUTPUT` with separate temporary files in this directory. `cmp` confirmed identical bytes, and `sha256sum` printed:

```text
a8d253e30a22411534610e8e2517e935e4aa6a1503a56a7e51de503b8be4f438  .entry-run-1.tmp
a8d253e30a22411534610e8e2517e935e4aa6a1503a56a7e51de503b8be4f438  .entry-run-2.tmp
```

Character checks passed, and `wc` confirmed one line and 129 characters/bytes in each file. The temporary output files were removed after verification.
