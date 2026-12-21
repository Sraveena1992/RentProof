# RentProof
Open index.html in a modern desktop browser. No installation or account required. Try Highlight changes, then Compare. Pick two photos in chronological order. Match framing, use alignment controls and inspect the orange overlay. Record dates and observations in notes. Print to PDF before closing. Repeat per room. Keep the full originals separately.

The app crops to 800 × 450 and flags overlapping pixels when any RGB channel differs by more than 42. This heuristic can miss fine marks and flag shadows or moved objects. Inspect the actual room. Reports contain photos and notes, so share carefully. Use Reset demo to clear your current pair. The HTML download saves only the application.

## Development
Python 3 with pip install playwright and playwright install chromium, then python verify.py. Linux system Chromium is preferred if installed. The test loads HTML in memory and uses synthetic images only. To restore history run git clone history.bundle rentproof from the extracted package root.
