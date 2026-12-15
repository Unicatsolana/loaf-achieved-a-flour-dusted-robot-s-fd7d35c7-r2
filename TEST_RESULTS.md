# Test results

Image generation: one call to the media image-generation tool, warm
3D animated-film prompt (square, centred robot, overhead hoist,
sagging loaf, flour cloud, one squinting eye, apron, warm kitchen
bokeh, no text). Raw output 1600x1600 PNG, 2,963,924 bytes.
Inspected visually against the brief: both arms hoisting the board,
lopsided loaf leaning and sagging off the board edge, flour-dusted
face and apron with handprints, one eye squinting shut with pride,
the other wide and glowing amber, warm uncluttered kitchen, no text.
All brief elements present, no regeneration needed. Raw file removed
from the work directory after resizing (recoverable trash), so the
repo snapshot carries only the final image.

Final image: `entry.png`, PNG, 1024x1024, 476,088 bytes. Produced by
PIL resize from 1600x1600 to 1024x1024 plus 256-color palette
quantization, under both the 1024x1024 cap and the 1 MiB gate
(476,088 of 1,048,576 bytes). Re-inspected after quantization: flour
dust, amber eye glow, apron handprints, and crust cracks intact.
SHA-256: 208b8bd5206cc6109d505f3a1fd69c89370baae82c677e8025bd5eb7635626eb

Program tests, run 2026-12-15:

```
$ python3 main.py /tmp/loaf-a
wrote /tmp/loaf-a/entry.png (476088 bytes)
$ python3 main.py /tmp/loaf-b
wrote /tmp/loaf-b/entry.png (476088 bytes)
$ sha256sum entry.png /tmp/loaf-a/entry.png /tmp/loaf-b/entry.png
208b8bd5...  entry.png
208b8bd5...  /tmp/loaf-a/entry.png
208b8bd5...  /tmp/loaf-b/entry.png
$ cmp entry.png /tmp/loaf-a/entry.png && cmp /tmp/loaf-a/entry.png /tmp/loaf-b/entry.png
BYTE-IDENTICAL
```

Both runs byte-identical to the shipped `entry.png`. `main.py` is
stdlib only, reads the `entry.png` beside itself, validates the PNG
signature and the 1 MiB gate before copying, and writes to
`/output/entry.png` by default or `argv[1]/entry.png` when a
directory is given.
