# One requested correction, two changed pages

**Working from a folder of PNGs?** [Download the coloring book practice set](https://github.com/ichbinhyeok/pyoji-paperback-proof/releases/tag/drawing-proof-v1.0.0). Find the duplicate and the blank among 52 files, then trace drawing 13 to its printed page. The ZIP includes a reference proof, a page map and an optional offline checker. [Try the same example in Pyoji](https://pyoji.com/coloring-book-maker?utm_source=github&utm_medium=readme&utm_campaign=drawing52#drawing-example).

Making a square picture book? [Find the one wrong page in a 24-page Canva-style PDF](square-picture-book/README.md) with two practice files.

An illustrator was asked to revise drawing 13. Four opening pages and a blank back after each of 50 drawings put that illustration on physical PDF page 29. The returned file still has 104 pages. How do you catch a second change?

I make Pyoji, which hosts the two synthetic practice PDFs below. This exercise runs locally. The script does not connect to a service. Keep private artwork and file paths out of public issues.

## Check the brief

Use Python 3.10 or later in this directory. The first argument lists the requested pages. The three values after the flag give the original and returned page counts and the observed changes. Use `none` for an empty set.

```sh
python -B -m unittest -v
python -B compare.py 29 --counts 104 104 29,31
```

Expect exit **1** and a hold on page **31**. Different page counts also require review because an insertion can shift everything that follows. Exit **2** means the check could not finish.

## Find the changes yourself

Download [the original interior](https://pyoji.com/tools/interior-art) as `original.pdf` and [the returned interior](https://pyoji.com/tools/interior-art-revised) as `returned.pdf`. Keep both in this directory. Use an isolated environment for the optional renderer. Installation may need internet access.

```sh
python -m pip install "PyMuPDF==1.28.0"
python -B compare.py 29 --pdf original.pdf returned.pdf
```

The second command should exit **1** with the following result.

```json
{"hold": true, "changed": [29, 31], "unexpected": [31], "missing": []}
```

Check this independently in a PDF viewer. Open both files side by side at physical pages 29 and 31 and compare the two drawings. Check the blank reverses at 30 and 32. As a control, run `python -B compare.py none --pdf original.pdf original.pdf`. Expect exit **0** and no changed pages.

The script compares visible page geometry, rotation and default RGB renderings at 72 dpi. Small marks, metadata changes and print problems may escape detection. A matching list cannot confirm that the artist made the requested edit. Inspect each change and the physical proof before approving a revision.

<details>
<summary>Which drawing belongs on each page? Check your answer and write a correction.</summary>

Match original page 29 to returned page 31, then original page 31 to returned page 29. Both pairs match. The illustrator swapped drawings 13 and 14. Restoring the order alone would still leave the requested edit undone.

> Please put the corrected drawing 13 on page 29 and restore drawing 14 on page 31. Keep pages 30 and 32 blank. Send a freshly numbered 104-page proof so I can compare it with the approved original.

For your own book, open the [Google Sheets page map](https://docs.google.com/spreadsheets/d/1xYIScGUqqjh1wmU4nvY2laBMM0-4pK4HApD1OGl5HHE/edit) and find drawing 13 on **Proof map**. The example filenames are placeholders. Copy the sheet before entering your own. Use section 04 of the [Notion proof checklist](https://spurious-toothpaste-4f7.notion.site/Paperback-Proof-Review-1ef9520996d082f08b77814cf03152d8) to track the correction through the next return. Both templates are optional.

</details>

## Practice with a missing edit, a replacement and a swap

This second exercise uses a different book of letter puzzles. Count the four opening pages and every blank back. Leave the cover out. Only physical page **29** may change. Save [A-baseline.pdf](https://pyoji.com/tools/revision-lab-a), [B-planned.pdf](https://pyoji.com/tools/revision-lab-b) and [C-returned.pdf](https://pyoji.com/tools/revision-lab-c) beside `compare.py`. All three have 104 pages.

Run each command separately with the renderer installed. The first and last deliberately exit with 1.

```sh
python -B compare.py 29 --pdf A-baseline.pdf A-baseline.pdf
python -B compare.py 29 --pdf A-baseline.pdf B-planned.pdf
python -B compare.py 29 --pdf A-baseline.pdf C-returned.pdf
```

| Pair | Changed pages | What to tell the illustrator |
| --- | --- | --- |
| A and A | None | Page 29 still asks for Z. Please send the requested edit. |
| A and B | 29 | Page 29 now asks for F. Check column 3 in rows 1 and 5 for the two matches. |
| A and C | 29 and 31 | Page 29 now asks for E. The Z puzzle moved to 31. Please restore the order and send a new proof. |

To verify the swap yourself, open A and C side by side. Match A29 to C31 and A31 to C29. Pages 30 and 32 should stay blank. The script above reports positions, so the swap needs that extra check.

For a second implementation, [download the practice kit](https://pyoji.com/tools/revision-lab-kit), extract it and inspect `verify_examples.py`. Run `python -B verify_examples.py` in its folder with PyMuPDF installed. It checks the swapped pages in grayscale and verifies the numbers below. You can also [compare the PDFs in a browser](https://pyoji.com/tools/compare-kdp-pdfs?utm_source=github#revision-lab). Keep A as the approved file when you check the next return.

## If a new drawing adds two pages

Start a fresh page map. For an 8.5 × 11 inch paperback with black ink on white paper, four opening pages and one blank back per drawing, the page count is `4 + 2 × drawings`. The full cover includes two 8.5 inch panels, two 0.125 inch bleeds and a spine of `pages × 0.002252` inches.

| Drawings | Pages | Minimum inside margin | Spine | Full cover width |
| ---: | ---: | ---: | ---: | ---: |
| 73 | 150 | 0.375 in | 0.337800 in | 17.587800 in |
| 74 | 152 | 0.500 in | 0.342304 in | 17.592304 in |

The cover grows by just 0.004504 inches. The minimum inside margin grows by 0.125 inches, affecting earlier drawings too. Review every page next to the spine and [recalculate the wrap](https://pyoji.com/tools/kdp-cover-mismatch#margin-lab). Confirm [KDP margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) and [cover dimensions](https://kdp.amazon.com/en_US/help/topic/G201953020) against the [current template](https://kdp.amazon.com/cover-calculator) for the final book.

### Using the calculator

The [Pyoji cover calculator](https://pyoji.com/tools/kdp-cover-mismatch) is a free, proprietary web app. You can compare two editions and download an SVG guide in your browser without an account or purchase. To reproduce the table, choose **73 to 74 drawings** and keep the four opening pages.

The [offline kit](https://pyoji.com/print-study/pyoji-revision-kit.zip) includes the shared calculation module, `print-specs.mjs`. The web app itself has no published open-source license. This repository contains the separate PDF comparison exercise.

## Did the two halves of each picture land on facing pages?

A printer can return all 32 pages at the right size while splitting every scene across a page turn. Try the [local spread check](facing_pages.py) with Python 3.10+ and PyMuPDF installed.

```sh
python facing_pages.py --demo
python facing_pages.py source.pdf interior.pdf > report.json
```

The demo builds two 32-page interiors in memory. With the closing page at the end, all 15 pairs face each other. Moving it to position 2 puts scene 1 on pages 3 and 4, opposite sides of one leaf. All 15 pairs now fail.

Use an interior without the cover, in left-to-right reading order. The source must have a single opening page, double-width spreads with an exact center split, then a single closing page. Both files must use matching heights and an integer single-page width in PDF points. No rotation, imposition or extra inner bleed. Keep both files on your device.

Check **all_in_order** as well as **not_facing**. A pair can move together. Repeated or edited images can yield unresolved matches. The tool compares exact 72 dpi RGB renders, so it cannot verify fine print, predict binding loss or identify an author's intent. Inspect the center of each picture separately. [See how to lay out a picture book](https://pyoji.com/guides/picture-book-layout?utm_source=github&utm_medium=readme&utm_campaign=facing32) or [check PDF dimensions](https://pyoji.com/tools/kdp-pdf-checker?utm_source=github&utm_medium=readme&utm_campaign=facing32#work). The web size check is separate from this local pairing test.

## Same cover width, 50 drawings on different pages

I make Pyoji. Run this second arithmetic exercise without uploading any artwork.

```sh
python -B layout_104.py > pages.csv
```

Remove the four opening pages and append two drawings. Both layouts have 104 pages, including a blank reverse for every drawing. The CSV has 50 moved rows and two inserted rows. Look for `13,29,25,26,moved`. An instruction to edit page 29 now points to drawing 15. Agree on the drawing number and its **new** page before requesting the change.

[Try the same four edits in the browser](https://pyoji.com/guides/kdp-coloring-book-cover-changes?utm_source=github). The map predicts positions. A swap in the returned PDF requires the separate pixel check above. Keep file names and artwork out of the correction brief.
