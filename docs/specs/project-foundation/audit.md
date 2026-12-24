# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Checked locally on 2026-12-23 with Python 3.12.3 on Linux:

- The foundation validator, the curriculum validator and the unit tests pass, with the standard library only.
- The Stockroom suite passes with pytest 9.2.0 and pytest-cov 7.1.0 from the hashed lock, in file order and in reverse order, with full branch coverage.
- The smoke reports a defect planted in the rules, a test that depends on order, a skipped test and a wrong count.

Repository read back on the same day: public, MIT, `main` at `b372891`, squash only, automatic deletion of merged branches, secret scanning and push protection on. The ruleset `main protection` (30372933) is active, without bypass; it requires a PR, resolved conversations and linear history, and blocks deletion and force push.

Not verified by this record: Windows, the required checks and Codex Review. Their evidence belongs to the PR.

## Sprint 2

Checked locally on 2026-12-23 with Python 3.12.3 on Linux:

- Every console and Python session of M00 was run, and the output matches the text, ignoring run times.
- The solutions catch all the planted defects of their exercises, and the project's own suite catches the six in the catalog.
- The three starts behave as documented: two have no collected tests, and one misses both defects.
- The daily loop activity was done by hand: the predicted test failed, passed after the change was undone, and no change was left.

Not verified by this record: the PowerShell commands of the environment lesson, Windows and Codex Review. The last two belong to the PR. The planted defects show what a suite detects, not that it is complete.

## Sprint 3

Checked locally on 2026-12-23 with Python 3.12.3 on Linux:

- Every console and Python session of M00 to M03 was run, and the output matches the text, ignoring run times.
- The consoles were also run with Python 3.12.13, which underlines more code in a traceback than 3.12.3. The lesson test ignores those lines.
- The solutions catch all the planted defects of their exercises, and the project's own suite catches the 32 in the catalogs.
- That last check found a gap in the suite: no test noticed accents saved as codes. A test was added.
- The three modules were written separately and then read together in English. The translations were read by sample.

Not verified by this record: the PowerShell exit code commands of M01, Windows and Codex Review. The last two belong to the PR. Two statements about the temporary folders of pytest in M03 come from its documentation and were not tested.

## Sprint 4

Checked locally on 2026-12-24 with Python 3.12.3 and 3.12.13 on Linux:

- Every console and Python session of M00 to M06 was run with both versions, and the output matches the text.
- The solutions catch all the planted defects of their exercises, and the project's own suite catches the 59 in the catalogs.
- The script of the bisect lesson and its first search have tests that run in a temporary folder.
- The three modules were written separately and then read together in English. The translations were read by sample.

Not compared by CI: the pdb sessions and the output of `git bisect`, copied from real runs with shortened paths and only the lines that matter. Not verified by this record: Windows and Codex Review, which belong to the PR.

## Sprint 5

Checked locally on 2026-12-24 with Python 3.12.3 and 3.12.13 on Linux:

- Every console and Python session of M00 to M08, and every console of M10, was run with both versions, and the output matches the text.
- The solutions catch all the planted defects of their exercises, and the project's own suite catches the 72 in the catalogs.
- Each example of the reference is a passage of a file or a real command. The commands written as comments inside a passage are not run by CI.
- The two modules and the reference were written separately and then read together in English. The translations were read by sample.
- The README had listed M01 to M03 twice since Sprint 4. It was corrected, and the validator now rejects a repeated, missing or misplaced entry.

Not compared by CI: the outputs of `--durations`, because the times change. The start of the flaky test exercise is not run, because it fails only sometimes. Not verified by this record: Windows and Codex Review, which belong to the PR.

## Sprint 6

Checked locally on 2026-12-24 with Python 3.12.3 and 3.12.13 on Linux:

- Every console of the projects and of their solutions was run with both versions, and the output matches the text.
- The solutions catch all the planted defects of the 8 projects and 12 challenges. The project's own suite catches the 131 in the catalogs, after six new tests for details that it did not notice before.
- The code of the quizzes was run, and each output agrees with the published answer.
- The projects, challenges and assessments were written separately and then read together in English. The translations were read by sample.

What the checks do not prove: the quality of an answer to a question or an interview, which depends on the rubric and on the person, and the time that a project takes, which is an estimate. The extensions of the projects are not run by CI. Not verified by this record: Windows and Codex Review, which belong to the PR.

## Sprint 7

Checked locally on 2026-12-24 with Python 3.12.3 and 3.12.13 on Linux:

- The pages in Portuguese and Spanish were read in full by reviewers who did not write them, and the learner's path was followed in English. All the corrections were applied in the three languages where they apply.
- The most important finding: in the first activity of the daily test loop, the command stopped at a different test from the one in the answer. The activity now runs the right file.
- The basic SQL that M05 needs, the seed of a random generator, `ANY` and the methods behind `with` are now stated before they are used.
- The reference consumer accepted the frozen files of this version and refused each invalid case. The file with planted code was read and never executed.

What the checks do not prove: that a site shows the content correctly, because no site uses it yet, or that the translations have no remaining mistakes. Not verified by this record: Windows and Codex Review, which belong to the PR.

## Sprint 8

Checked locally on 2026-12-24 with Python 3.12.3 on Linux:

- The red has a contrast of 4.04:1 with the navy background and 4.29:1 with the light one, so it is used in shapes, not in small text. At 24 pixels, the book and the code symbol lose detail.
- The README was seen in a simulation of GitHub, on desktop and mobile widths, light and dark.
- After the merge of Sprint 7, one Windows test failed on main, and another one failed in the only repeated run, so main stays red until this PR. The cause: on Windows, pytest also reads the folders beside the one of the test, and another test deleted one of them at that moment. The failure was reproduced on Linux with the Windows branch of pytest, and disappears with `--confcutdir`. The quizzes now use it. The numbers in the README come from the last run in which main was green, after Sprint 6.

Not verified by this record: how each site shows the preview image, which the maintainer uploads in the settings of GitHub, and Windows and Codex Review, which belong to the PR.

## Sprint 9

Checked on 2026-12-24:

- The Windows failure did not return: Sprint 8 passed on Ubuntu and Windows in the PR and on main, and the README now uses the numbers of that run on main.
- The description, the website, the MIT license and the 20 topics of the repository match the content and need no change.
- This sprint changes only the presentation, the notes and their checks.

This record is part of the version, so it was written before the tag. The tag, the release and the preview image are checked after the publication, outside this file.
