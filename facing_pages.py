"""Match original two-page scenes to a left-to-right interior PDF. No uploads.

python facing_pages.py --demo
python facing_pages.py source.pdf interior.pdf > report.json

Requires PyMuPDF. The source uses one opening leaf, double-width spreads,
then one closing leaf. No cover, rotation, added inner bleed or imposition.
Exact 72 dpi RGB matches only. Review text across the seam separately.
"""
import argparse
import hashlib
import json
from collections import defaultdict
import fitz


def fingerprint(page, box):
    pix = page.get_pixmap(clip=box, colorspace=fitz.csRGB, alpha=False)
    return pix.width, pix.height, hashlib.sha256(pix.samples).digest()


def check(source, proof):
    if source.needs_pass or proof.needs_pass or len(source) < 3 or not len(proof):
        raise ValueError("Use unlocked PDFs with an opening, spreads and a closing page.")
    w, h = source[0].rect.width, source[0].rect.height
    if not (72 <= w <= 1440 and 72 <= h <= 1440 and w.is_integer()):
        raise ValueError("Use a single-page width in whole points and page sides from 1 to 20 inches.")

    def geometry(page, width):
        if page.rotation or abs(page.rect.width-width) > .01 or abs(page.rect.height-h) > .01:
            raise ValueError(f"Unexpected page geometry at page {page.number+1}. Check layout and rotation.")

    targets = defaultdict(list)
    originals = defaultdict(list)
    for p in proof:
        geometry(p, w)
        targets[fingerprint(p, p.rect)].append(p.number+1)
    order = []
    for p in source:
        wide = 0 < p.number < len(source)-1
        geometry(p, 2*w if wide else w)
        for side in range(2 if wide else 1):
            key = fingerprint(p, fitz.Rect(side*w, 0, (side+1)*w, h))
            originals[key].append(len(order)+1)
            order.append(key)

    def locate(key):
        hits = targets[key]
        return hits[0] if len(hits) == len(originals[key]) == 1 else None

    positions = [locate(k) for k in order]
    scenes = []
    for i in range(1, len(source)-1):
        left, right = positions[2*i-1:2*i+1]
        if left is None or right is None:
            status = "unresolved"
        elif left % 2 or right != left+1:
            status = "not_facing"
        elif left != 2*i:
            status = "paired_but_moved"
        else:
            status = "in_place"
        scenes.append(dict(scene=i, source_page=i+1, left=left, right=right, status=status))
    return dict(proof_pages=len(proof), expected_pages=len(order), opening=positions[0],
                closing=positions[-1], not_facing=sum(s['status']=='not_facing' for s in scenes),
                unresolved=sum(s['status']=='unresolved' for s in scenes),
                all_in_order=positions==list(range(1,len(proof)+1)),
                seam_review="manual", scenes=scenes)


def demo():
    with fitz.open() as src:
        for i in range(17):
            wide = 0 < i < 16
            page = src.new_page(width=720 if wide else 360, height=360)
            for j in range(2 if wide else 1):
                page.insert_text((360*j+38, 170), f"Sheet {i+1} / half {j+1}", fontsize=16)
        with fitz.open() as ok:
            for page in src:
                for x in range(0, int(page.rect.width), 360):
                    leaf = ok.new_page(width=360, height=360)
                    leaf.show_pdf_page(leaf.rect, src, page.number, clip=fitz.Rect(x,0,x+360,360))
            good = check(src,ok)
            ok.select([0,31,*range(1,31)])
            shifted = check(src,ok)
            if not good['all_in_order'] or shifted['not_facing'] != 15:
                raise RuntimeError("Unexpected demo result")
            return dict(normal=good, shifted=shifted)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demo', action='store_true')
    parser.add_argument('files', nargs='*')
    args = parser.parse_args()
    if args.demo and not args.files:
        result = demo()
    elif not args.demo and len(args.files)==2:
        with fitz.open(args.files[0]) as source, fitz.open(args.files[1]) as proof:
            result = check(source, proof)
    else:
        parser.error("Use --demo or specify source.pdf interior.pdf")
    print(json.dumps(result, indent=2))
