# RentProof 4.2 review
The submitted baseline is [4.1.0](https://github.com/Sraveena1992/RentProof/releases/tag/v4.1.0). This update preserves that tag.

## What a renter can check
1. Start a new case. Enter a ₹9,000 deposit and charges for a ₹600 lock and ₹700 painting job. Select painting as the target of the next comparison.
2. Delete the lock charge. The original selection logic kept a list position, which can now refer to another charge. The revised selector retains C2, even when it moves to the top. Deleting C2 clears the selection.
3. Without attaching pictures, print the statement. The original print path required a pair. The revised report shows ₹8,300 and explicitly lists the missing photo link. A half-complete pair still blocks printing to avoid silently omitting evidence.
4. Saved labels are snapshots. Renaming or deleting a referenced charge adds a warning in the report. A label does not prove the charge is justified.

## What the checks can establish
Run python verify.py and python challenge.py after installing Playwright and its browser. Set CHROME_BIN to a Google Chrome executable to override the default browser. The first suite checks the user flow. The second evaluates the production functions with fresh fixtures. It is not a customer study.

- The original 24 development pairs reuse a single furnished room.
- The additional suite draws five seeded layouts of rectangles, six offsets per layout, brightness shifts and bounded pixel noise. Eighteen pairs have a 10 × 10 red patch, twelve have no patch. Each comparison checks the central 760 × 410 region. The detector is given neither the offset nor the patch location. The evaluator knows both. Counts are exact for this generator only.
- A separate Python calculation checks the UI balances and offer direction for 100 generated statements and three boundary cases. Use seed 421. These cases use three fixed decision roles and integer INR amounts.
- Color, camera rotation, shadows, repeated patterns, different viewpoints and real damage can produce materially different results. Never infer legal responsibility from a highlight.

## Codex work record
The participant asked for stronger evidence against the published rubric. Codex inspected the selector and print code, wrote regression cases, exercised the browser offline, implemented an independent numerical check and prepared a separate release. Browser tests check interactions while the numerical suite checks arithmetic independently. No external inference service processes household photos. Earlier model routing, reasoning settings and token usage were not captured. No additional model use is attributed to those tasks.

## Local Google Chrome run
All 103 financial checks passed. All 30 translations were recovered. The changed-pixel test flagged all 1,800 injected pixels and no other pixels inside the evaluated area. No pairs were skipped. The offline print and selection regressions also passed. See the tagged Actions run for the independent hosted execution.
