# Optional deterministic baseline

`python scripts/develop.py --help` (Python 3, Pillow and NumPy). Use actual accessible paths. Run per image with deliberately chosen parameters; inspect actual results and adjust from the source. The script is not a full raw developer and is not an object-removal or automatic lens-profile tool. It handles standard 8-bit RGB exports, honors EXIF orientation, converts embedded color profiles to sRGB, and can apply moderate exposure, tonal, saturation, color gain and sharpness changes. It exports high-quality JPEG, not RAW or HDR; output EXIF is intentionally omitted to avoid stale metadata and privacy surprises, while originals are unchanged. If EXIF retention is needed, use a different supported workflow or separately copy verified safe fields and correct orientation/dimensions. No network dependency or external upload.

`--quad` optionally maps four normalized source points (TL TR BR BL) into a rectangular frame with the source aspect ratio and a conservative crop-derived output size. It is a manually selected perspective/crop correction, not automatic detection. Points must lie inside the source and form a convex, clockwise quadrilateral. Use measured guides and avoid excessive transformation; a near-full-frame quad is often sufficient. Do not use it to force the photographed plane to be frontal when that changes artistic intent. If a rotation or other geometric correction is needed beyond the supported mapping, use an available photo editor or additional verified deterministic geometry operations; never invent borders. Inspect full frame for stretched edges. The script rejects existing output paths.

Example (illustrative, not a universal preset):
```
python scripts/develop.py input.jpg output.jpg --exposure 0.12 --shadows 0.08 --highlights 0.08 --contrast 0.06 --saturation 1.04 --sharpen 0.25
```
A neutral run with all defaults changes encoding and normalizes orientation/color space but applies no creative changes. Use the host's image editing tools for operations outside this script's scope, as available and required. Do not install packages or access external services without appropriate authorization.
