# One requested correction, two changed pages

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
