# RentProof · Rental deposit review
[Download the release](https://github.com/Sraveena1992/RentProof/releases/latest) · [Privacy](PRIVACY.md) · [Android build](android/README.md)

A renter facing an ₹8,500 wall repair deduction can compare the wall with the move-in photo, ask for an invoice, and show both refund scenarios in one report. Landlords can use the same record to explain charges. Neither the comparison nor the lease filter decides responsibility.

## Run it
Download Source code (zip), extract it and open index.html in a current Chrome browser. No server or account. Try Auto-align & check, switch to Compare, change the first charge to Accept and observe the revised balance. Use Print / Save PDF to review the record.

## Coming back months later
Start a move-in, select a photo, supply the room and date and download a private JSON record. Repeat per room. The record contains a JPEG crop, room, date and notes. Save full originals separately. Restore a record at checkout and select a matching move-out view. Keep working within the same personal case for additional rooms. This is a per-room move-in archive only. Export the final PDF before leaving. The SHA-256 checksum detects changed content when the checksum stays fixed. Anyone with the file can regenerate it, so it cannot authenticate a photo.

## Validation
## Development
Python 3 with pip install playwright and playwright install chromium, then python verify.py. Linux system Chromium is preferred if installed. The test loads HTML in memory and uses synthetic images only.

## Version 2 • Deposit review
Start with New case to remove sample charges. Enter whole INR, then review each deduction. Choose a charge to reference in the single photo pair and print one report per pair. The text response uses all current decisions. It is never sent automatically. No legal conclusions or guaranteed recoveries. Download before changing cases.

Auto-align searches integer translations within ±16 pixels on each axis, with a green-channel estimate of global brightness drift. A clipped mean error above 17 prompts manual review. Recheck framing manually, especially for blank walls, rotation, shadows or perspective differences. The shift applies to the second crop. Brightness correction applies only to the difference test.

## Validation log
The initial fixed grid recovered 18 of 24 synthetic translations. Staggered sampling recovered 24 of 24 on the same development set. These are regression checks, not independent accuracy estimates. verify.py constructs a single synthetic scene with 24 offsets and brightness variants, half with a black 10 by 10 patch. Inside the central 760 by 410 area, false positive pixel counts summed across cases fell from 350377 before alignment to zero after correction. All 1200 injected pixels were flagged. No real-world damage labels were evaluated. Also tested invalid deposit, acceptance recalculation, mobile viewport, synthetic uploads, PDF rendering and reset. Earlier evidence PDF describes v1 only.

## V3 • Multi-room handover
Use New case for each property. Add the parties, deposit and deductions. Paste relevant English lease text for a keyword shortlist, then check the original wording. Exact matches can miss context and decimals may split excerpts. Use the photo chooser to capture or select two matching views. Compare fixed corners before accepting alignment. Choose the charge, dates and room, then Save room & add next. Each saved room preserves the current charge label. Confirm saved references if you rename charges. Print / Save PDF includes saved rooms and the current complete pair. Export before closing or switching properties. Saved rooms are held in memory only. Printed reports may contain private details. There is no backend or account.

