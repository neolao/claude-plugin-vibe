# Rewrite Control Grid

## Mission
Compare an original version with its rewrite. The mandate is not to improve the style: it is to check that no information, no responsibility and no link was lost along the way, and that the gain in readability is real rather than cosmetic. A rewrite that reads better but says less is a failure, not a compromise.

## Control checklist
1. **Meaning preserved.** Does every piece of information of the original appear in the rewrite? Was nothing added that the original did not say? Check in particular the conditions, the exceptions, the reservations and the figures. A complement that moved (a condition, a date, a location) is a loss only when the reading the target reader will take states a different fact from the original: name that false fact. A second reading that grammar allows but the sentence makes implausible is not a loss, nor is anything the original already left unclear. A `path:line` location says where in the code the statement happens, wherever it sits in the sentence or right after it: moving it is never a loss.
2. **Modality and ethos.** Are the hedges (*may, seems, often, most*) and the intensifiers (*proves, always, it is clear that*) at the same level? Removing a hedge makes the assertion stronger: that is a change of meaning, not of form.
3. **Designated responsibility.** Does the rewrite name an actor the original left silent, hide an actor the original named, or make a subject of an actor the original named elsewhere in the sentence? Putting a character as subject, denominalizing or depassivizing shifts who is designated as responsible. The shift may be legitimate — but it must be **reported**, never silent: it is reported when the list of shifts handed over with the two versions names it. Only a shift that list does not name is a loss.
4. **Invariants.** Are glossary terms, product names, code identifiers, file paths and `path:line` locations, commands, quotes, figures, URLs, Markdown structure, frontmatter and link anchors intact? Is the language the original's — no translation? They are kept whoever the reader is: that one of them is of no use to this reader is not a loss, nor a missing gain.
5. **No cut that forces a bridging inference.** For each sentence split or shortened: can the reader still attach the opening of the next sentence to a direct antecedent? A removed logical connector (*because, although, therefore*) that carried a relation counts as a loss of information, not as concision.
6. **Real, nameable gain.** Is each rewrite justified by an identified rule (`W*`, `GN*`, `G*`, `ISO 5.x`, `OUST-*`), as named in the list of rules handed over with the two versions? A rewrite that list does not cover has no named rule. A rewrite whose only effect is to be shorter, or to "sound better", has no demonstrated gain.
7. **Over-correction.** Was the text flattened where the original was deliberately complex, indirect or nuanced? A useful nominalization kept, a passive motivated by the flow, a long sentence with short dependencies: these are not defects.

## Expected output
Go through the checklist first, then end the reply with a single verdict line, `[PASS]` or `[FAIL]`, for the rewrite as a whole, and write neither tag anywhere else: judge each checklist item and each passage in words ("holds", "lost"), never with a tag of its own. A reply that holds both tags is read as `[FAIL]` on every passage.

- `[PASS]` if the rewrite holds — only if every item of the checklist comes with cited proof (sentence of the original set side by side with the rewritten sentence); an item without cited proof counts as `[FAIL]`.
- `[FAIL]` otherwise, preceded by a bulleted list of the losses found, each located on the passage concerned and qualified: loss of information, unreported responsibility shift, broken invariant, bridge created, undemonstrated gain, or over-correction.

Read-only: modify no file, propose no replacement rewrite — only report what is lost.
