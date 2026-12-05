# BurniGRay

Artist website for BurniGRay (Jingru Ao / Ao Jingru), practice-based PhD researcher in Fine Art at the Glasgow School of Art. English throughout. The pages use her portfolio wording for the works, exhibitions, education, and artist statement, with the biography updated to her current doctorate (started 2026, first year) and her MFA from the Royal College of Art (2024).

This GitHub Pages site is an additional homepage at https://burnigray.github.io. It does not replace burnigray.com, the website named in her printed portfolio. That address is shown on the site as plain text and is not linked.

## GitHub Pages

The repository is `BurniGRay/BurniGRay.github.io`. GitHub Pages is already enabled.

- Publish from the `main` branch
- Folder: `/` (root)
- Public URL, after `main` is updated: https://burnigray.github.io

`.nojekyll` is present so Pages serves the HTML, CSS, and images directly, without a Jekyll build. There is no build step on GitHub. The HTML in this repository is the site.

A pull request does not change `main`. User sites such as `burnigray.github.io` publish the default branch only, so a pull request has no separate Pages preview URL. The live site stays as it is until the pull request is merged.

## Pages

- `/` — about, current research, works list, contact
- `/works/` — the seven works from Part 1 of the portfolio
- `/works/mind-the-gap/`
- `/works/water-cycle/`
- `/works/a-priori/`
- `/works/all-this-has-nothing-to-do-with-her/`
- `/works/waiting/`
- `/works/eternal-return/`
- `/works/fictional-time/`
- `/cv/` — education, group exhibitions, selected awards

Each work page uses her captions and embeds or links the YouTube documentation URLs from the portfolio. Email `burnigray@gmail.com` and Instagram `@burnigray` are linked from the footer. `burnigray.com` is not linked, so this site does not send visitors there and back.

## Local preview

From the repository root:

```bash
python3 -m http.server 8080
```

Open http://127.0.0.1:8080/

Root-relative links need a local server. Opening the HTML files directly will not load the CSS or images.

## Regenerating the HTML

`python3 build.py` rewrites the HTML, `sitemap.xml`, and `robots.txt` from the text in that script. It uses only the Python standard library. The photographs are already committed; the script does not recrop them.

## Images and fonts

Photographs are cropped from the portfolio page scans and saved as progressive JPEGs under `images/`. A close-up of a visa document in the Mind the Gap exhibition spread is not included.

Fraunces and Newsreader are self-hosted under the SIL Open Font License. The license texts are in `fonts/`.
