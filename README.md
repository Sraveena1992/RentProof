# RentProof
Open index.html in a modern desktop browser. No installation or account required. Try Highlight changes, then Compare. Pick two photos in chronological order. Match framing, use alignment controls and inspect the orange overlay. Record dates and observations in notes. Print to PDF before closing. Repeat per room. Keep the full originals separately.

The app crops to 800 × 450 and flags overlapping pixels when any RGB channel differs by more than 42. This heuristic can miss fine marks and flag shadows or moved objects. Inspect the actual room. Reports contain photos and notes, so share carefully. Use Reset demo to clear your current pair. The HTML download saves only the application.

## Development
Python 3 with pip install playwright and playwright install chromium, then python verify.py. Linux system Chromium is preferred if installed. The test loads HTML in memory and uses synthetic images only. To restore history run git clone history.bundle rentproof from the extracted package root.

## Version 2 • Deposit review
Start with New case to remove sample charges. Enter whole INR, then review each deduction. Choose a charge to reference in the single photo pair and print one report per pair. The text response uses all current decisions. It is never sent automatically. No legal conclusions or guaranteed recoveries. Download before changing cases.

Auto-align searches integer translations within ±16 pixels on each axis, with a green-channel estimate of global brightness drift. A clipped mean error above 17 prompts manual review. Recheck framing manually, especially for blank walls, rotation, shadows or perspective differences. The shift applies to the second crop. Brightness correction applies only to the difference test.

## Validation log
The initial fixed grid recovered 18 of 24 synthetic translations. Staggered sampling recovered 24 of 24 on the same development set. These are regression checks, not independent accuracy estimates. verify.py constructs a single synthetic scene with 24 offsets and brightness variants, half with a black 10 by 10 patch. Inside the central 760 by 410 area, false positive pixel counts summed across cases fell from 350377 before alignment to zero after correction. All 1200 injected pixels were flagged. No real-world damage labels were evaluated. Also tested invalid deposit, acceptance recalculation, mobile viewport, synthetic uploads, PDF rendering and reset. Earlier evidence PDF describes v1 only.

## V3 • Multi-room handover
Use New case for each property. Add the parties, deposit and deductions. Paste relevant English lease text for a keyword shortlist, then check the original wording. Exact matches can miss context and decimals may split excerpts. Use the photo chooser to capture or select two matching views. Compare fixed corners before accepting alignment. Choose the charge, dates and room, then Save room & add next. Each saved room preserves the current charge label. Confirm saved references if you rename charges. Print / Save PDF includes saved rooms and the current complete pair. Export before closing or switching properties. Saved rooms are held in memory only. Printed reports may contain private details. There is no backend or account.

The V3 archive contains RentProof-v3.bundle. Run git clone RentProof-v3.bundle rentproof to restore the history. The standalone app is RentProof/index.html.
