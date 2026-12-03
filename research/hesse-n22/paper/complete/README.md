# Projective simulation of Hesse measurements

The complete technical edition covers the qutrit Hesse problem and the four-dimensional flagged Hesse problem. Both global extremality questions remain open.

[Download the complete PDF with embedded evidence](https://github.com/sparklesviii23/solved-conjectures/releases/download/hesse-complete-paper-2026-12-02/hesse-complete-edition.pdf) or [open the smaller reading copy](hesse-reading-edition.pdf). Both files contain the same 840 pages. The [record index](record-index.tsv) gives PDF page numbers for 248 historical records. The opening technical review states the current results. The historical records retain the original wording, scope, and intermediate bounds. In particular, the certified independent radius of 1/12000 applies at visibility 3/4. The phased-SIC curve has a separate guarantee at the Hesse visibility.

The complete PDF contains six ZIP attachments. Together they preserve the 9,656 Hesse files in the archived research manifest, including scripts, solver outputs, logs, proofs and exact certificates. Five additional attachments contain the SHA-256 manifest, page index, technical review source, publication replay log and edition build script. The separate four-conjecture queue and auxiliary software checkout fall outside the research scope.

## Extract and check the evidence

Use Poppler, unzip and a SHA-256 utility. Run the following commands in a directory that contains the complete PDF.

```sh
mkdir evidence
cd evidence
pdfdetach -saveall ../hesse-complete-edition.pdf
for archive in hesse-evidence-*.zip; do unzip -qo "$archive"; done
shasum -a 256 -c hesse-files.sha256
```

## Rebuild the edition

Use the extracted workspace as ROOT. Place the additional review files in the paths shown below. Install Pandoc, Chromium and uv. Set CHROME to the Chromium executable. The build reproduces the content. PDF metadata and archive timestamps can vary.

```sh
mkdir -p paper/n22-technical-report
cp n22-visibility.tex publication-replay.log paper/n22-technical-report/
(cd paper/n22-technical-report && tectonic n22-visibility.tex)
uv run --with pymupdf --with pikepdf --with reportlab python build.py "$PWD" hesse-files.sha256 build-output
```
