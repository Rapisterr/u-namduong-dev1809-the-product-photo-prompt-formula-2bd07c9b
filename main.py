import os

ENTRY = (
    'Swap []: "E-commerce studio shot of [product/material/colour] on '
    '[surface], [background] seamless sweep, [lighting: softbox overhead-left '
    '+ reflector right], [angle: 45° high, straight-on], [lens: 70mm, f/11], '
    '[frame: centred, 15% margin, 4:5 crop], '
    '[style: bright high-key catalogue], label/front to camera, '
    'tack-sharp, true colours, soft shadow; '
    'no people/hands/text/watermark/clutter."\n'
    'Example: "E-commerce studio shot of coral silicone earbud case on white '
    'acrylic riser, pale-blue seamless sweep, lighting: softbox overhead-left '
    '+ reflector right, angle: 45° high, straight-on, lens: 70mm, f/11, '
    'frame: centred, 15% margin, 4:5 crop, '
    'style: bright high-key catalogue, label/front to camera, '
    'tack-sharp, true colours, soft shadow; '
    'no people/hands/text/watermark/clutter."'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
