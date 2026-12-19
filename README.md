# CN Desk – DGCA Pariksha helper (Chrome extension)

CN Desk opens as a side panel in Chrome next to Pariksha. For one student at a time it:

1. **Start** – takes mobile, email, gender, the studio photo (auto-cropped to 631×645, face ≈ 70%, under 195 KB) and the two final BVC files (used exactly as given).
2. **Scan** – takes the 5-page scanned stack (signature, 10th pass certificate, 10th marksheet, 12th certificate, Aadhaar) as one PDF or one file per document; straightens, trims and whitens each page and warns about blurry/dark scans.
3. **Read** – one click sends the scans to Claude and fills in the answer. The Claude key lives in `extension/key.js`, which is not on GitHub: copy that file into the `extension` folder on each PC.
4. **Review** – shows every value, splits name and address, calculates percentages (cut off at 2 decimals), and flags mismatches (name, father's/mother's name, DOB), bad Aadhaar check digit, marks over maximum, etc. Fixed answers (CPL, the NOs, same address) can be switched per student.
5. **Labels & files** – places the handwriting-style "Sl. No" labels (pictures in `extension/labels`, drawn by `py -3 tools/make_labels.py extension/labels`; drag, resize, ✕ to remove) and builds all files under the Pariksha limits (photo ≤195 KB JPG, signature ≤70 KB JPG, documents ≤500 KB PDF).
6. **Pariksha** – does the routine clicks, fills the registration form, login email, personal details (with the NO→YES address fix), flight crew details (education + subjects) and attaches all 11 files with "BVC already in DGCA" in the two BVC boxes.

**NIOS** (Physics and/or Maths passed at the National Institute of Open Schooling): choose it in step 1. That adds a NIOS BVC box, a NIOS certificate after the 12th sheet in the stack, a "10+2 Equivalent / NIOS" education row (the school row becomes "10+2 without PM"), the NIOS board and pass mark 33 on that subject, and the 16-row Documents page: the NIOS subject's Pass Certificate and Board Verification rows get the NIOS certificate and NIOS BVC, and the other subject's rows get the school's. Row 14 (XII Equivalency Certificate) is left for you. Label pictures for these rows are named `nsl…png`; if one is ever missing, step 5 shows what to write on the sheet by hand.

It **never** presses Submit, Save, Save and Next, Login or final submit, never types CAPTCHAs or passwords, and **saves nothing about students**: details live in memory only and are wiped by **Done** or by closing Chrome.

## Install on each PC (once)

1. Get the CN Desk folder from whoever set it up (it includes `key.js` with the Claude key; GitHub's **Download ZIP** does not) and put it somewhere permanent, e.g. `Documents\CN Desk`.
2. In Chrome open `chrome://extensions`, switch on **Developer mode** (top right). If an older CN Desk is listed, **Remove** it first.
3. Click **Load unpacked** and choose the CN Desk folder (the one with `manifest.json` in it).
4. Click the puzzle-piece icon in the toolbar and pin **CN Desk**. Clicking it opens the side panel.

To update: replace the folder with the new version and press the ↻ reload button on the CN Desk card in `chrome://extensions`.

## Scanning

HP app → Scan → load the stack in the **document feeder** (printed side up, top edge first) → Source **Document Feeder**, Preset **Document**, Color, 300 dpi → Scan → Save as **PDF**. Drag the PDF onto the panel's Scan step. Documents can also be uploaded one by one.

## For developers

- `extension/` – the extension (Manifest V3). `extract.js` (name/address/percent/checks), `imaging.js` (scan clean-up, photo crop, PDFs), `content.js` (runs on Pariksha pages), `panel.*` (side panel).
- `test/make_fixtures.py` – turns pages saved from Pariksha into test copies with the personal details replaced.
- `test/make_testdocs.py` – makes fake scans/BVCs (and a plain stand-in photo; copy a real face over `photo.png` to test face cropping); `test/e2e.mjs` – runs a normal student and a NIOS student through every step in Chromium (needs Playwright, `npm i playwright`):
  `py -3 test/make_testdocs.py td` then `node test/e2e.mjs td shots`. Set `PW_CHROME` to a Chrome/Chromium path to use your own browser, and `CN_REAL_CLAUDE=1` to send the fake scans to the real Claude API (one call) instead of a typed answer.
- `test/nios.check.mjs` – quick NIOS checks without a browser: `node test/nios.check.mjs`.
- `tools/make_labels.py` – draws the "Sl. No" label pictures.
