# Delivery and quality gates

## Visual review, per image

Compare source and edited photo side by side, both fitted to screen and zoomed into important areas. Inspect geometry, proportions, frame edges, people, object placement, small lettering, book spines, artwork, high-contrast edges, clipping, halos, denoise smearing, posterization, and any retouch seams or repeated textures. Check that the improvement actually helps; reduce strength if it looks artificial. For a local edit compare regions outside the mask against the aligned developed original. Exact unchanged pixels are possible before final compression if only a masked composite is used; do not claim them after global tone or geometry edits.

## Batch gate

- Maintain source → intended output → verified output mapping. One separate photo per intended input, in order. Never rely on a tool's caption or the filename alone as proof of content.
- Use original filename stems plus `_edited`, keeping the original extension if the export format matches (e.g. `IMG_9652_edited.jpeg`). Use a deterministic suffix only to resolve collisions; never invent descriptive filenames. Never reuse the same temporary tool output path for multiple final files; capture or copy each actual result before it is overwritten when supported.
- Open and decode each final file. Check dimensions, orientation, aspect ratio, meaningful file size, and visually match it to its corresponding source. Compare hashes for exact duplicates; optionally perceptual hashes/contact sheet for near duplicates (review flags visually; two intentionally similar source photos may be valid).
- Confirm no collage or thumbnail substituted for a full photo, no missing entries, no unexpected duplicate of the first input, no links to originals mislabeled as edits. No upscaling unless requested. Crop only as needed; report significant dimension losses or aspect changes. For a failed photo retry it separately if possible, otherwise list it as incomplete.
- Export high-quality JPEG (typically 94–97, 4:4:4 where supported) or requested format. Convert to sRGB with an embedded profile for ordinary sharing; preserve original metadata where safe and supported. Never invent EXIF values; normalize orientation and avoid stale thumbnails. Disclose material metadata loss if relevant. Originals remain unchanged. If format/HDR metadata cannot be preserved, disclose that if it matters.
- Deliver one native gallery of individual full-resolution outputs when the host supports it; verify the gallery contains the complete batch and does not reference originals or reduced previews as final files. If gallery or batch saving is unavailable, prefer one ZIP with the original-derived filenames. Do not imply a ZIP automatically imports into iOS Photos. Separate file links are a last resort.
- Only return links or attachments verified in the current environment. If a ZIP is created, inspect its member names and test archive integrity; include only intended outputs. Do not promise that a link persists beyond host support.
- In the final response, briefly state what was changed and any content reconstruction, incomplete correction, important crop or limitation. No unnecessary process detail; lead with downloadable results.

## Acceptance examples

1. Six input street photos produce six unique individual full-photo files, not one first photo repeated five times plus a collage. A preview is optional.
2. A vertical library image stays vertical; a landscape market image stays landscape.
3. A retouched desk photograph does not pass just because the cap and hand are gone: check the foreground chair remains and that visible details outside the repair match the original.
4. A domed hall edit fails if its engraved words change, even when the visual result is attractive.
5. If the edit tool is unavailable, no fictional edit claims: process supported conventional corrections or provide transparent partial results.

6. A mobile batch of four named JPEG inputs is delivered as one native gallery if available; otherwise one verified ZIP of four JPEGs with original-derived names. No claim of Save All unless actually supported.
