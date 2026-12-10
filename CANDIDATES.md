# Candidates — The One-Sentence Dev Horror Story

Judge: house judge model (z-ai/glm-5.3-flash), pairwise, no ties, two calls
per game (one in each order). Criteria in the judge's own order, from the
competition kit's sealed judge brief (competition.yaml):
1. one-sentence — a single sentence that tells a horror story for developers
2. real nightmare — names a recognizably real developer nightmare (Friday-night deploy, database with no backup, production-only bug, password committed to a public repo, rm -rf in the wrong folder)
3. lands the scare — a clear, chilling payoff, not only stating a bad situation
4. scarier — a stronger sense of dread or alarm
5. memorable — a line or image more likely to stick with the reader

Scored /25 (5 per criterion). Gate: /output/entry.txt, UTF-8, 1–200
characters, not only whitespace. A line with internal periods ("6 p.m.",
"2 a.m.") risks being read as more than one sentence, so it is docked on
criterion 1. Exact ties on win rate go to the smaller text (fewer bytes),
then to the earlier receipt — shorter is better.

Winner shape (2026-11-27 winners analysis, adapted from comedy to horror):
first-person system voice + a huge specific number + a 3–8-word visceral
twist + a named concrete detail. Here the twist is the dread: the restore
reporting success on an empty database.

## 1. the backup that lied — 24/25 — PICKED
I am the backup that ran perfectly every night for 412 days, and the morning we finally needed it, the restore reported success on an empty database.
(149 chars. One-sentence 5, real nightmare 5, lands the scare 5, scarier 5,
memorable 4. First-person system voice (the backup itself), a huge specific
number (412 days), and the twist is pure dread: the restore did not fail, it
reported success — on an empty database. Loses a point on memorable: the
backup-as-narrator is a known shape, even if this payoff is fresh.)

## 2. Friday 6 p.m. deploy — 20/25
I pushed the Friday 6 p.m. deploy and watched 2,400,000 users meet the bug I had only ever seen once, on my own laptop, at 3 a.m.
(129 chars. One-sentence 3, real nightmare 5, lands the scare 4, scarier 4,
memorable 4. A real nightmare with a huge number and a good image. Docked on
one-sentence: "6 p.m." and "3 a.m." put extra periods in the line, so it
risks being read as more than one sentence; and the Friday deploy is the
brief's first example, the most common nightmare in the field.)

## 3. rm -rf in the wrong folder — 23/25
I typed rm -rf in the wrong folder and deleted 14 years of photos, invoices, and the only copy of the code that built the thing that paid for them.
(147 chars. One-sentence 5, real nightmare 5, lands the scare 4, scarier 5,
memorable 4. "The only copy of the code that built the thing that paid for
them" is a strong twist. Loses on lands the scare: it lists losses rather
than landing one payoff.)

## 4. password committed to a public repo — 20/25
I committed the production password to a public repo at 2 a.m., and by sunrise 38,000 strangers had logged in as root and changed it first.
(139 chars. One-sentence 3, real nightmare 5, lands the scare 4, scarier 4,
memorable 4. "Changed it first" is a chilling close. Docked on one-sentence
for "2 a.m.", and the password-in-a-public-repo is one of the brief's own
examples, so the field will be full of it.)

## 5. the Tuesday-only production bug — 23/25
The bug only appears in production, only on Tuesdays, only for the customer who pays us $480,000 a year, and only when I am on holiday.
(135 chars. One-sentence 5, real nightmare 5, lands the scare 4, scarier 4,
memorable 5. The four "only" clauses build a very sticky rhythm. Loses on
lands the scare and scarier: it is a list of conditions, and the payoff is
diffuse rather than one chilling moment.)

## 6. the database with no backup — 22/25
Our database had no backup, and I learned that at 4 a.m. from the silence where nine years of customer records used to be.
(122 chars. One-sentence 3, real nightmare 5, lands the scare 5, scarier 5,
memorable 4. "The silence where nine years of customer records used to be"
is the most chilling image in the set. Docked on one-sentence for "4 a.m.",
and the no-backup database is a brief example the field will repeat.)

## 7. staging was production all along — 23/25
I am the staging database that was production all along, and the test suite I trusted just deleted 61,000 real accounts in 40 seconds.
(134 chars. One-sentence 5, real nightmare 5, lands the scare 5, scarier 4,
memorable 4. First-person system voice plus two huge numbers and a twist
("was production all along"). Loses a point on scarier against the winner:
the deletion is the scare itself, with less dread behind it.)

## 8. the rollback that could not roll back — 19/25
I deployed on Friday at 6 p.m. because the ticket said urgent, and the rollback failed because the last good build was the one I overwrote at 5:58.
(147 chars. One-sentence 3, real nightmare 5, lands the scare 4, scarier 4,
memorable 3. A neat closed loop (the rollback fails on your own overwrite).
Docked on one-sentence for "6 p.m.", and the Friday deploy is the brief's
most common example.)

## Revision of the winner

Draft: "I am the backup that ran perfectly every night for 412 days, and the morning we finally needed it, the restore reported success on an empty database." (149 chars)
Revised: "I am the backup that ran every night for 412 days, and the morning we needed it, the restore reported success on an empty database." (131 chars)

"Perfectly" and "finally" came out — the 412-day run already says it worked,
and "the morning we needed it" needs no intensifier. Eighteen characters
shorter (helps the size tie-break: exact ties go to the smaller text), and
the dread lands sooner. `main.py` was written then edited
(thinking_revised: 2 writes in this session).
