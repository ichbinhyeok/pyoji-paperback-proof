# KDP picture book bleed check for a Canva PDF

A 24-page interior can open at the right size and still have one short page. Here are two practice files with the same page count. Both use an 8.5 × 8.5 inch paperback trim, full bleed and left-to-right reading order.

1. Download [the mixed-size interior](square-mixed.pdf) and [the comparison copy](square-bleed.pdf).
2. View them one page at a time. Set the viewer to actual size. Check the dimensions of pages 6, 7 and 8 individually. A document summary may only show the first page.
3. Look at the peach strip. On an even page it runs down the left edge. On an odd page it runs down the right. The other two strips sit above and below the trim.

<details>
<summary>Reveal the changed page and measurements</summary>

Page 7 in the mixed file measures 612 × 612 points. It has no extra paper. The other 23 pages and all 24 pages in the comparison copy measure 621 × 630 points (8.625 × 8.75 inches). The extra width is 9 points. The extra height is 18 points.

</details>

## Apply the check to your own book

- For edge-to-edge art, use the full-bleed dimensions on every page. If an image stops at the trim, extend the background in the source. Simply changing the page size can leave a white line.
- For an entirely bordered book without bleed, a square 612 × 612 point page is expected. Confirm the setting before making changes.
- For wide art, plan the facing pair first and export individual pages in reading order. Keep the cover in its own file. Use the [official KDP table](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) for other trim sizes.

These marked sheets are for practice only. Keep your manuscript private. Do not upload these examples to KDP or post your book in an issue.

I make Pyoji. For the exercise, set **8.5 × 8.5 inches**, **24 pages**, **Premium color** and tick **Interior artwork needs bleed**. Choose the interior PDF. Check the reported page sizes only. The colored bands intentionally reach the edges. Switch back to your own print settings before checking your manuscript.

You can [inspect your own PDF in the browser](https://pyoji.com/tools/kdp-pdf-checker?utm_source=github&utm_campaign=square24#work) or [map a story to 24 or 32 pages](https://pyoji.com/guides/picture-book-layout?utm_source=github&utm_campaign=square24#templates). Always check the final book in Print Previewer.

## A different error: every page is too wide

[Download the one-page handout](canva-square-bleed.pdf) or [open the two oversize and corrected samples in the browser](https://pyoji.com/tools/kdp-pdf-checker?utm_source=github&utm_medium=guide&utm_campaign=square_bleed#print-practice). Both sample interiors are 24 pages and 630 points tall. The oversize file is 630 points wide. The corrected file is 621 points wide. Only the outside edge needs the extra 9 points of width.
