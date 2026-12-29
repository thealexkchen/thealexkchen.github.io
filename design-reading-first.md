# Reading-first design alternative
<!-- Development note; this branch is not the deployed website. -->

This is an alternative, not a merge request. The home page's original authored
language, personal links, and contact information stay where the author put them.
No content/home.md edit, no homepage copywriting, and no change to score data or
the catalog's scientific evidence classification.

## What differs

- **Home:** a shorter aurora field retains its existing interactive instrument
  controls. The introduction, contact, interests and core belief come into view
  sooner. The existing research reviews section gets a visible heading, a compact
  reading register, and a one-column phone layout.
- **Research reviews:** sticky subject guide on wide screens, compact subject
  links on phones, searchable editorial register, live result count and explicit
  clear/empty-state actions. Original link titles, evidence notes, and subject
  categories are preserved.
- **Project index:** replaced the ornamental ringed planet with a small abstract
  multiple-basin contour field. This is decorative mathematical artwork, not
  measurement. Source in `tools/project-index.mjs` and generated HTML agree;
  links/redirects into the review index are retained in the generator. Project
  priority, evidence caveats and data remain unchanged.

No other atlas page is restyled: a scientific simulator, literature review, and
archive should retain different visual grammars rather than adopt a universal
dashboard look.

## Preview locally

Switch to `design/reading-first` and run `python3 -m http.server 8000`.
Open the root, `research-reviews.html`, and `project-index.html`. The site
itself is unchanged until a branch is explicitly selected and merged.

To regenerate the project index: `node tools/project-index.mjs`.
