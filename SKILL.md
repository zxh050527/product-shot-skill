---
name: product-shot-skill
description: Turn reference photos into consistent single-product packshots, transparent PNG assets and an offline product gallery. Use for e-commerce image cleanup, SKU catalog updates, product sorting or exporting a filtered catalog as one long PNG. 支持商品实拍重绘、透明底单品图、分类图库和整页长图。
---

# Product Shot

Work in the user's language. Use their project conventions, output folder and most recent corrections. Scope the work to the request. A sorting change should never trigger new image generation.

## Identify and match

- Inspect the actual photos. Group views of the same item. Distinguish variants by model, color, flavor, size and packaging. Keep gift sets separate from individual items.
- Record visible brand, exact product name, category, packaging and per-unit specification. For a six-pack of 330 mL cans, use 330 mL for a single can. For a lamp or a shoe, use meaningful model, finish or size information instead. Leave optional facts blank. Batch questions about essential unknowns and keep working on confirmed items.
- Preserve source files and an existing catalog's IDs. Match by variant before adding a new ID. Keep IDs independent of display order. Never put private photo paths, contact information or internal notes in a shared catalog.

## Produce one asset per variant

Use an available image editing tool with the original photo as a visual reference. Request real transparency. If no image tool is available, offer to build a gallery from supplied images and disclose that they are unedited. The companion HTML does not generate or retouch images.

Adapt this prompt to what you can see.

> Create a single studio packshot of [exact item] from the reference. Preserve its silhouette, scale, perspective, seams, closures, material, surface finish, printed layout, logos and legible text. Keep [identifying details]. Use soft directional light and believable highlights. Remove environmental reflections, clutter and cast shadows outside the product. Keep natural glass refraction or fine fabric texture. Show the complete item with clear padding on a transparent background. Add no props, badges, extra copy or unseen packaging.

Compare output with the original at full resolution. Check text and small symbols, colors, reflections, proportions, cutouts and edges on light and dark backgrounds. Correct discrepancies before replacing any approved asset. For exact label reproduction favor preserving original pixels. Flag unresolved text errors. Save approved assets separately as stable-ID-name-variant.png.

## Build or update a catalog

When the user has an existing site, preserve its layout, filters, export mechanism and unrelated assets. Update its data, matching image references, cached export data and counts. For a new gallery use the bundled gallery.html. Keep a working copy of the source template. It is a standalone HTML document with a JSON array in the script element with id="items".

1. Read the previous gallery's JSON when updating. Preserve order unless directed. Move entire records to reorder and keep category order consistent with the full view.
2. For each approved item set name, category, spec and src. Use a base64 image data URL for src. Use only trusted raster images for imports. The sample drawings are separate from the JSON and appear only when the array is empty.
3. Use the recipe in README.md for batch generation. Escape less-than characters in serialized JSON. Never insert untrusted names as HTML. Keep originals outside the published folder. Embedded files can include metadata, so use approved derivatives.
4. Open the resulting HTML in Chrome. Check totals, category filters, narrow and wide layouts, and images in both themes. Click Export PNG for the requested selection. Verify first and last rows, text, and the downloaded image dimensions. A page export includes the entire selected grid. A portable HTML includes every category.
5. If requested, package approved PNGs and gallery with relative paths in a UTF-8 ZIP. Reopen it and verify counts. Report paths, changes and remaining limitations. Do not publish externally unless requested.
