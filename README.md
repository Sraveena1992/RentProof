![RentProof demo showing a ₹2,500 gap between the listed balance and the refund offered](docs/cover.png)

# RentProof

**Compare the room. Reconcile the refund. Keep the evidence.**

[**Try the live demo →**](https://rawcdn.githack.com/Sraveena1992/RentProof/1da645eff434e978830b30c6f75293462e5e9fd0/index.html) · [Offline download](https://github.com/Sraveena1992/RentProof/releases/latest) · [Privacy](PRIVACY.md) · [Android](android/README.md)

[![Inspection tests](https://github.com/Sraveena1992/RentProof/actions/workflows/check.yml/badge.svg)](https://github.com/Sraveena1992/RentProof/actions/workflows/check.yml)

RentProof helps renters and property managers answer two separate questions at handover. **Do the numbers add up?** And **what did the room look like when the keys changed hands?** It puts both answers into a printable record without asking anyone to upload a lease or bedroom photo.

## Try the 60-second case

The demo uses fictional amounts and a synthetic room. No account or personal files needed.

| Checkout statement | Amount |
|---|---:|
| Original deposit | ₹60,000 |
| Wall repair · challenged | −₹8,500 |
| Cleaning · receipt requested | −₹3,200 |
| Replacement key · accepted | −₹800 |
| **Balance if all charges apply** | **₹47,500** |
| Owner’s offer | ₹45,000 |
| **Unexplained difference** | **₹2,500** |

1. Change the offer to **47500**. The difference disappears. The wall repair remains disputed.
2. Add another **Deep cleaning** charge for **3200**. RentProof flags both lines and keeps them in the calculation until you review them.
3. Select **Auto-align & check**, then **Compare**. Drag across the wall above the sofa. The orange overlay marks changed pixels.
4. Preview the response and select **Print / Save PDF**. Review the text before sharing. Nothing is sent automatically.

## From move-in to checkout

| When | What to do | What you keep |
|---|---|---|
| Moving in | Start a personal case. Choose one photo per view, name the room and set the date. | Private JSON record with a JPEG crop, date and notes. Save the original separately. |
| Moving out | Restore a record, select a matching checkout photo, check the alignment and choose a charge. | A side-by-side comparison and a change overlay. |
| Reviewing charges | Mark each line, enter the offer and paste relevant English lease text if useful. | A draft response with the amounts to clarify. Keyword matches need review. |
| Handing over | Save each room in the tab, then print the combined report. | A PDF for both parties. Review names, photos and excerpts before sharing. |

## What works offline?

Download the release ZIP and extract it. Open **index.html** in a current Chrome browser. HTML, CSS, JavaScript and the demo are inside that file. Canvas processes photos locally, Web Crypto checks records and the browser prints the PDF. The Android build bundles the same page and requests no Internet permission.

The third-party raw.githack.com demo is for fictional data only. For real inspection photos, download the release and use it locally. The hosted demo needs a connection for its first load and may need one on refresh. For an offline inspection, use the extracted file and locally stored images. Browser memory clears on reload. Export each move-in record and the final report before closing. A cloud file provider or printer may transfer files separately.

> **Keep records private.** JSON files are unencrypted. SHA-256 detects a changed payload when the original checksum is retained. Someone can regenerate the checksum. It cannot establish a capture date or prove who caused damage.

## How to read a warning

- A refund gap is an arithmetic difference. It can reflect an omitted item, a typo or a separate payment.
- Duplicate checks require matching amounts and names after normalising whitespace and case. Two identical charges can be legitimate.
- Alignment searches ±16 pixels on each axis and estimates a global brightness shift. Rotation, shadows, moved furniture and extreme angles can give misleading highlights. Check the original photos.

## Reproduce the checks

```bash
python -m pip install playwright
python -m playwright install chromium
python verify.py
```

Set CHROME_BIN to your Chrome executable to run against Google Chrome. The suite checks mobile width, offline arithmetic, duplicate flags, photo comparison, PDF generation, two-room export, reset, archive restoration and rejection of edited records.

The first alignment grid recovered 18 of 24 known shifts. Staggered sampling recovered 24 of 24 on the **same synthetic development set**. The set reuses one scene with different offsets and lighting. Real rental photo accuracy and deposit recovery rates remain unmeasured.
