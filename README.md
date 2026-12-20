# Product Shot

**From camera roll to product catalog.** A reusable AI skill for studio-style product images, paired with an offline gallery that exports a whole collection as a single PNG.

[简体中文](README.zh-CN.md) · [Download the gallery](https://github.com/zxh050527/product-shot-skill/raw/refs/heads/main/gallery.html) · [Read the skill](SKILL.md) · [MIT](LICENSE)

![A 500 mL iced tea bottle in the original phone photo and as an AI-redrawn transparent packshot](iced-tea-comparison.png)

The checkerboard shows transparency. Check fine print against the original before publishing an AI redraw.

## Try it without an AI account

![Product Shot gallery showing six illustrated products grouped into drinks, care and home](preview.png)

1. Save [gallery.html](gallery.html) using GitHub’s **Download raw file** button. Open it in desktop Chrome.
2. Click **+ Images** and give the batch a category. The first batch replaces the six sample illustrations. Add another batch for a second category.
3. Toggle the background to inspect transparent edges. Choose a category and click **Export PNG** to capture the whole filtered page, including rows below the fold.
4. Click **Save HTML** before closing. The file embeds **all categories** and their original image bytes, even if a filter is active.

The gallery runs locally with no server, build step or network requests. It accepts PNG, JPEG and WebP. Import approved images only, since embedded files may retain metadata. Large images consume browser memory. Use smaller derivatives or split large collections.

## Use the AI skill

For Codex, install into your personal skills directory and start a new session.

```sh
git clone https://github.com/zxh050527/product-shot-skill.git "${CODEX_HOME:-$HOME/.codex}/skills/product-shot-skill"
```

Attach a few photos and try this prompt.

> Use $product-shot-skill to turn these photos into transparent PNGs. Keep the embossed logos and the brushed metal finish. Group the two views of the same lamp together. Build an offline catalog by finish and export a long PNG for each finish.

The skill guides an image-capable agent through variant matching, reference editing and visual checks. Image editing requires a compatible tool and may send references to its provider. The offline gallery handles presentation only. Check fine print, color and geometry against the actual product before publishing.

## Build from a spreadsheet

Export an ordered UTF-8 CSV as `products.csv`. Keep images in the CSV folder or a subfolder. The optional `spec` column can hold a size, finish, model or per-unit amount.

```csv
file,name,category,spec
images/01.png,Citrus Soda,Drinks,330 mL
images/02.webp,Studio Lamp,Home,Saffron
```

Run with Python 3.9+ from the cloned repository. No packages required.

```sh
python3 build.py products.csv collection.html
```

Row order controls display order. The builder refuses to overwrite an existing file. Keep the CSV and original images as your editable source. Only the name, category, spec and image bytes go into the gallery.

## Contributing

Small, reproducible examples are welcome. For rendering issues include the browser, viewport width and a synthetic image you can share. Keep customer assets out of public issues.
