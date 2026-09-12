---
name: Daniel Acuna’s academic website
description: Poster-scale identity and an open, readable academic record.
colors:
  green: "#064f46"
  green-deep: "#033e37"
  lime: "#e5f0ca"
  lavender: "#b6a9ed"
  paper: "#f6f7f1"
  ink: "#173c35"
  muted: "#51675c"
  line: "#cad3c6"
  light-line: "#658579"
  focus-violet: "#7254bd"
  heading-violet: "#7866ad"
  inset-sage: "#e9eee3"
  topic-line: "#a7b7a0"
  topic-muted: "#4a6753"
  evidence-muted: "#45634d"
  reader-stage: "#e6e9e3"
  reader-control-line: "#93a88e"
  course-line: "#b8c7a4"
  white: "#fff"
typography:
  display:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(6rem, 10.4vw, 10rem)"
    fontWeight: 650
    lineHeight: 0.92
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(50px, 6.4vw, 86px)"
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: "-0.035em"
  section:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(34px, 3.8vw, 50px)"
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "21px"
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: "-0.018em"
  body:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1.65
  action:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 500
    lineHeight: 1.65
  citation:
    fontFamily: "ui-monospace, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.55
  study-title:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(26px, 2.8vw, 36px)"
    fontWeight: 600
    lineHeight: 1.16
    letterSpacing: "-0.018em"
  paper-title:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(30px, 3.8vw, 52px)"
    fontWeight: 600
    lineHeight: 1.13
    letterSpacing: "-0.035em"
  figure-caption:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.6
  resource:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "14px"
    fontWeight: 550
    lineHeight: 1.65
rounded:
  square: "0"
spacing:
  gutter: "clamp(22px, 5.5vw, 88px)"
  compact: "10px"
  label: "12px"
  inset: "16px"
  inline: "20px"
  control-gap: "22px"
  row-gap: "25px"
  row-block: "30px"
  column-compact: "35px"
  column-medium: "40px"
  column-wide: "65px"
  column-open: "72px"
components:
  button-primary:
    backgroundColor: "{colors.green}"
    textColor: "{colors.paper}"
    typography: "{typography.action}"
    rounded: "{rounded.square}"
    padding: "12px 21px"
  button-primary-hover:
    backgroundColor: "{colors.green-deep}"
  button-lavender:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.green-deep}"
    typography: "{typography.action}"
    rounded: "{rounded.square}"
    padding: "12px 21px"
  button-lavender-hover:
    backgroundColor: "{colors.lime}"
    textColor: "{colors.green-deep}"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.green}"
    typography: "{typography.action}"
    rounded: "{rounded.square}"
    padding: "12px 21px"
  button-outline-hover:
    backgroundColor: "{colors.green-deep}"
    textColor: "{colors.paper}"
  search-field:
    backgroundColor: "transparent"
    textColor: "{colors.green}"
    padding: "7px 0"
    width: "100%"
  filter-select:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.green}"
    padding: "10px 27px 10px 10px"
    width: "100%"
  main-navigation:
    backgroundColor: "{colors.green}"
    textColor: "{colors.lime}"
  publication-row:
    textColor: "{colors.ink}"
    padding: "30px 0"
  topic-control:
    backgroundColor: "transparent"
    textColor: "{colors.green}"
    rounded: "{rounded.square}"
    padding: "18px 0"
  cv-view-navigation:
    textColor: "{colors.ink}"
    padding: "17px 0"
  pdf-toolbar:
    backgroundColor: "{colors.lime}"
    textColor: "{colors.ink}"
    padding: "12px 16px"
  teaching-record:
    textColor: "{colors.ink}"
    padding: "28px 0"
  online-teaching:
    backgroundColor: "{colors.lime}"
    textColor: "{colors.ink}"
    padding: "44px"
  portrait-replay:
    backgroundColor: "transparent"
    textColor: "{colors.lime}"
    rounded: "{rounded.square}"
    padding: "10px 0"
  selected-study:
    textColor: "{colors.ink}"
    padding: "40px 0 48px"
  research-figure:
    backgroundColor: "{colors.white}"
    padding: "16px"
  research-figure-caption:
    textColor: "{colors.muted}"
    typography: "{typography.figure-caption}"
  paper-resource:
    textColor: "{colors.ink}"
    typography: "{typography.resource}"
    padding: "5px 0"
  paper-bibtex:
    backgroundColor: "{colors.inset-sage}"
    textColor: "{colors.ink}"
    typography: "{typography.citation}"
    padding: "16px"
  citation-copy:
    backgroundColor: "transparent"
    textColor: "{colors.green}"
    rounded: "{rounded.square}"
    padding: "6px 10px"
---

# Design System: Daniel Acuna’s academic website

## Overview

**Creative North Star: "Scientific symposium"**

A large typographic introduction gives way to a readable academic record. Deep green fields, pale lime, lavender punctuation, and Archivo connect the expressive identity to selected studies, original scientific figures, compact publication rows, teaching, and the CV. The system changes density with the reading task while retaining the same typography, edges, and link behavior.

This is a scan of the implemented system, not a record of a user-approved overall visual direction. “Scientific symposium” and the descriptive color names are provisional implementation language. The initial redesign authorization supplied no binding palette, typeface, approved comp, or standing workflow preference. Subsequent user corrections confirm objective academic language, matching PDF and website typography, and an ASCII/dither interpretation of the actual portrait with a dramatic assembly and pointer response. Research collaborators, prospective students, and scientific readers remain an inferred audience. Preserving the portrait's recognizable identity and accurately representing the academic record are durable constraints.

**Key Characteristics:**

- A single variable sans serif spans poster display, reading text, and compact metadata.
- Broad color fields and fine rules organize open rows without card chrome.
- Square actions, restrained icon movement, and visible keyboard focus carry interaction.
- Mobile layouts preserve the content order and shift supporting metadata above the record.
- Expressive portrait motion settles into a still, readable identity image.
- Original figure panels retain their scientific colors and labels, with source attribution and full-size access.

The normative tokens above describe the current implementation. [PRODUCT.md](PRODUCT.md) owns product facts; the [surface brief](.impeccable/surfaces/academic-site.md) owns the homepage composition, candidate 4 / seed 17925912, and the unapproved decision reference. The implementation contract remains in [_layouts/academic.html](_layouts/academic.html). Primary extraction sources are [academic.css](assets/css/academic.css), [academic includes](_includes/academic/), [the paper layout](_layouts/paper.html), [academic.js](assets/js/academic.js), [portrait.js](assets/js/portrait.js), and [cv-reader.js](assets/js/cv-reader.js).

The [research-extension finish review](.impeccable/review/research/finish-review.md) returned **ship**, with no material fixes. It validated ten captures across desktop, mobile, and the 768px user viewport, supported by 321 passing checks. The detector ran once in degraded regex mode because parser dependencies were missing and supplied typography advisories rather than computed contrast evidence; the independent reviewer manually checked contrast and the craft floor. This extends the established identity without a new approved comp. Earlier portrait behavior and the 14-page Archivo CV retain their prior verification; this review does not reapprove that identity or independently reverify every source record.

## Colors

The palette combines a dark green identity field with a quiet paper reading surface and two lighter accents.

The sidecar's tonal ramps are generated swatch previews, not additional implemented palette tokens.

### Primary

- **Symposium green** (`green`) anchors the header, hero, footer, primary actions, and links; `green-deep` supplies darker hover states and text on lavender.

### Secondary

- **Pale lime** (`lime`) carries text on green and the research browser, online teaching, and PDF toolbar backgrounds.

### Tertiary

- **Lavender** (`lavender`) marks display punctuation, the hero CV action, text selection, and focus on green. `heading-violet` is the darker punctuation variant on paper; `focus-violet` marks keyboard focus on light surfaces.

### Neutral

- **Reading paper** (`paper`) is the main background; **green ink** (`ink`) is the default text; `muted` supports dates, authors, helper text, and counts.
- `line` divides the academic record on paper; `light-line` divides dark fields. `topic-line`, `topic-muted`, and `evidence-muted` support controls and evidence on lime.
- **Inset sage** (`inset-sage`) distinguishes citations and code. `reader-stage` sits behind white PDF paper, with `reader-control-line` defining reader controls. `course-line` divides the numbered course sequence on lime.
- **White** (`white`) also provides scientific figure paper. Preserve each source figure's own data colors; they are evidence, not additions to the interface palette.

**The Surface Contrast Rule.** Use the implemented light-surface and dark-surface text/focus pairings; lavender display punctuation is not a substitute for readable body text.

## Typography

**Display and body font:** locally hosted Archivo, falling back to Arial and sans-serif. **Citation font:** ui-monospace, falling back to monospace. The variable font supplies intermediate weights without adding a second display family. Headings balance their line breaks; body paragraphs have a maximum measure of 72ch.

The downloadable CV embeds static Archivo regular (400), bold (700), and italic (400), keeping the PDF and website in the same family. Matching the PDF typography to the website is a confirmed user preference; preserve it when regenerating the academic record.

The frontmatter hierarchy records the default desktop roles: display for the home identity, headline for interior page titles, section for publication section headings, title for publication names, body for prose, label for filter labels, action for buttons, and citation for BibTeX. This is an observed hierarchy, not a uniform mathematical scale. Introductory prose, articles, and compact academic records use their own reading sizes in the stylesheet.

Selected studies use `study-title`, with a 27ch heading measure; local paper titles use `paper-title`, capped at 34ch. `figure-caption` keeps sources and attribution compact, and `resource` identifies the direct paper actions. Original chart typography remains embedded in the source figure and is not restyled as Archivo. Dense labels may require the linked full-size panel on mobile; the corresponding finding remains readable semantic text.

Display type retains its tight tracking and line height at each breakpoint. Interior headings and mobile records become smaller without inheriting the home display treatment. Dates and years use tabular numerals. Metadata remains sentence case, and links are identifiable by placement, underlining, or a directional icon.

**The Reading Scale Rule.** Reserve poster-scale type for identity; maintain the smaller title, prose, and metadata roles when extending the academic record.

## Layout

The shared content wrapper centers at a maximum width of 1248px with the fluid gutter token on both sides. The header allows 1440px. General reading content narrows to 790px. Wide introductory and research sections use paired columns, while publication and CV pages pair a narrow supporting rail with a flexible record column. Publication rails start at 235px with a 65px gap; CV rails start at 210px with a 75px gap. Supporting rails are sticky on wide screens.

The stylesheet has responsive transitions at 1050px, 800px, and 560px, plus a large-display adjustment at 1600px. At 1050px, rails and column gaps contract. At 800px, the navigation becomes a disclosure, publication filters move above results, and the CV contents become a horizontally scrollable row. At 560px, paired content, publication records, and CV records stack; publication dates and types form a short horizontal line above their titles. Filters retain a two-column arrangement with a full-width search field. The compact PDF toolbar keeps the page count and zoom together, wrapping only when needed.

Selected study rows pair equal prose and figure columns with a fluid 32–72px gap. They stack at 800px and below, placing the evidence after its corresponding prose. Paper pages pair a reading column of up to 760px with a bibliographic rail of at least 180px; at the same breakpoint, the rail follows the reading content behind a top rule. Paper headers have a 1020px maximum width. Figure paper uses the frontmatter padding, reduced to 8px at 560px; the source panel is always contained in full. Long citations wrap inside their inset, and resource actions wrap onto additional lines.

Section spacing varies with density: the home reading areas have broad vertical space, while publication rows, CV records, and utility controls use the smaller extracted rhythm. Reuse the relevant existing pattern rather than applying one section gap everywhere. Page text, long links, and citations wrap within their content column; wide article tables and the PDF stage have local overflow handling.

Print styles remove site navigation and tools, use white paper and dark text, and avoid splitting academic records. Responsive values and print behavior live in the stylesheet; the sidecar records breakpoint metadata without introducing another spacing scale.

## Elevation & Depth

The implemented interface has no box shadows. Broad background changes, thin borders, spacing, and type establish depth. Citations sit on an inset sage field; white PDF paper rests on a muted stage without a fabricated shadow. The PDF toolbar is sticky, while desktop side rails retain their own reading position.

**The Flat Surface Rule.** Extend the existing tonal and ruled separation; do not add floating card shadows to record rows or controls.

## Shapes

Actions have square corners. The homepage portrait translates the supplied photograph into a dense raster field of ASCII glyphs and dither marks, preserving Daniel's recognizable face and pose. Its nearly 4:5 silhouette resolves into sparse marks at the shoulders, with the dark image ground composited into the green field using lighten blending. The artwork is contained proportionally, not cropped into a card. Fine rules divide content instead of rounded containers. Native select and input affordances remain intact. SVG icons use a consistent open stroke and directional geometry, rather than an icon font.

The portrait is [daniel-acuna-ascii.png](assets/images/daniel-acuna-ascii.png), derived from [the supplied photograph](assets/images/profile_pic.png). Its [adjacent provenance record](assets/images/daniel-acuna-ascii.png.json) records the exact prompt, source, dimensions, and rendering limitations. It is a raster interpretation, not editable ASCII text or scientific data.

Scientific figures are separate evidence assets. Selected panels are extracted from original works, then displayed proportionally on white without further cropping or recoloring. Preserve complete axes, labels, legends, and error bars. The [research asset manifest](.impeccable/research-assets-manifest.json) and adjacent image sidecars record extraction, source, license, and correction provenance.

## Components

### Buttons

The primary action is green on paper, the lavender action is used against the identity field, and the outline variant has a green border and transparent fill. Padding and color variants are normative in the frontmatter; the default minimum height is 48px, with smaller contextual text sizes in the mobile hero and compact controls in the PDF tools. Hover changes the background, and arrow icons move 3px horizontally. Disabled buttons retain their label and use 0.55 opacity with a default cursor.

Keyboard focus uses a visible 3px outline offset by 5px, switching to lavender against green. Button colors transition over 0.2s; icon movement takes 0.25s with the shared easing curve. Reduced-motion preference removes transitions and animation.

### Inputs / Fields

Publication search uses a bottom rule and an inline search icon; filters use native bordered selects with a 44px minimum height. Labels stay visible above fields. Search text and selections update the results count and URL parameters; the empty state offers a reset. The standalone site search uses a full-width outlined field and communicates loading failure in its status text. Do not substitute placeholder text for labels.

### Navigation

The main navigation uses lime text on green, with an underline for hover and the current page. At smaller widths, the Menu button controls a wrapping list; Escape closes it and returns focus. Without JavaScript, the main links remain visible. The CV format switch is a pair of links to real reading and PDF URLs, with an underline border and stronger weight identifying the current view.

### Publication and CV records

Publication rows are open, ruled records: year and format at the side, followed by a title linking to its local paper page, authors, venue, direct resources, and textual topic/citation links. These links are not pill chips. The archive retains its native BibTeX disclosure, selectable code block, and copy status feedback, while the paper page makes the complete citation continuously visible. CV records pair a date with a title and supporting lines. Neither pattern has card chrome.

### Selected studies and original figures

Three homepage studies follow the hero. Each combines a linked title, venue/status, a research question, a bounded finding, direct study/PDF/citation actions, and a corresponding original figure panel. The figure links to its full-size asset; its caption credits the work and links the source, applicable Creative Commons license, and published correction where present. Keep uncertainty and limitations beside the finding. Source panels may be extracted from a larger figure, but their plotted content stays intact in the layout. These rows are evidence for reading, not promotional cards.

### Paper reading and citations

All 72 publication records have a local reading page with title, authors, venue/status, available resources, bibliography, and related-research links. Fourteen pages reproduce an original abstract with source/license attribution. Other records use the heading About this work for an available summary and link to the original publication/abstract; records without a linked online text explain that limitation. Never relabel a summary as an abstract.

Paper-page BibTeX is visible in an inset sage block, with square Copy BibTeX and Download BibTeX actions. The text remains selectable and the download remains a native link without JavaScript. Copy reports success only after the clipboard write succeeds; failure tells the reader to select the text manually. Resource labels describe actual destinations such as PDF, code, data, preprint, or publication record, and inactive resources do not render. These actions preserve native navigation.

Production analytics records successful citation copies and resource clicks using catalog paper identifiers and resource types. It does not collect search text or clipboard contents. This measurement adds no visible interface state or navigation delay; implementation details belong to the measurement documentation.

### Research topic browser

Research-area buttons are ruled text rows on lime. A stronger weight and visible arrow mark the selected topic through `aria-pressed`; inactive arrows remain hidden while retaining their space. Topic selection changes the adjacent evidence panel without scrolling the page. Its short reveal combines clipping and blur over 0.45s; reduced motion disables it. With JavaScript unavailable, all evidence panels remain readable and the topic controls are hidden.

### Teaching records and course sequence

Campus and homepage teaching records extend the ruled academic-row pattern: date or provider at the side, title and supporting information alongside, then a single column on mobile. The online specialization uses a square lime field with a descriptive heading, provider below it, summary, and an action beside a numbered three-course list. Its paired columns become one at 800px; padding contracts from 44px to 28px, then 25px by 22px at 560px. The course titles link directly to their destinations. Keep provider labels subordinate to the work they describe; omit redundant section labels when the content already provides the context.

### Animated portrait

The actual portrait assembles over 2.4 seconds from displaced character bands. Pointer movement creates a pronounced localized displacement and ripple that decays completely; the renderer stops requesting frames once the entrance and pointer response have settled. The text Replay portrait control restarts the entrance and works with keyboard, mouse, and touch. Touch movement itself does not drive the ripple, preserving page scrolling.

The WebGL canvas is a decorative enhancement over the semantic image. The original ASCII raster stays available with its alt text; reduced motion, absent JavaScript, unavailable WebGL, or a lost graphics context retain or restore the still image. Reduced motion and print suppress the animated layer. Offscreen and hidden-page states pause drawing, and canvas resolution is capped at twice the rendered size. This more dramatic motion is specific to the user-requested portrait; ordinary controls retain their short transitions.

### PDF reader

The lime toolbar shows the page count and zoom above continuously stacked PDF pages. Readers scroll the document without next/previous controls or a separate vertical scrolling panel. Nearby pages render on demand; page dimensions reserve space before rendering. The status line communicates loading and errors, and each page has a visible number. Fit-width zoom responds to resize and preserves the reading position. Rendered pages have selectable text layers. Existing page-number fragment links still open at the requested page. An iframe and direct file link preserve access when the enhanced reader cannot load; the text CV remains a separate route.

The reader overlays the PDF's URI annotations with native, keyboard-focusable links. Link regions follow the page viewport at every zoom level, inherit the site's focus ring, and show a quiet green hover tint.

### Media coverage

Paper citations and selected homepage studies show compact, directly linked outlet names beneath the bibliographic details. Paper pages provide a header link to their media section, where full article titles appear below outlet/year metadata in a simple ruled list. The CV uses the same full list and compact links beside the relevant publications. University news, syndication, editorials, and non-English coverage are labeled in the full list. Papers without verified coverage show no empty section. The shared source is `_data/media.json`.

## Do's and Don'ts

### Do:

- **Do** reuse Archivo, the existing surface pairings, and the appropriate reading hierarchy.
- **Do** separate academic records with space and fine rules, keeping dates and source metadata legible.
- **Do** preserve visible focus, real destination links, reduced motion, and readable fallback content.
- **Do** keep the supplied portrait authentic and distinguish factual records from visual decoration.
- **Do** use factual academic labels and describe the research methods and subjects directly.
- **Do** retain original figure colors, complete plotted panels, uncertainty, attribution, and full-size links.
- **Do** distinguish source-attributed abstracts from summaries and keep paper citations visible and usable without JavaScript.

### Don't:

- **Don't** add rounded card shells or shadows to the implemented record patterns.
- **Don't** turn topic links into decorative badges or replace field labels with placeholders.
- **Don't** apply the homepage display scale to publication titles or CV records.
- **Don't** describe the provisional visual language, inferred audience, or decision mock as user-approved preferences.
- **Don't** replace objective research descriptions with corporate slogans or promotional claims.
- **Don't** recolor scientific data to match the interface or crop away axes, legends, or error bars.
