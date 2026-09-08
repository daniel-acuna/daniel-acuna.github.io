---
name: Daniel Acuña’s academic website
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
---

# Design System: Daniel Acuña’s academic website

## Overview

**Creative North Star: "Scientific symposium"**

A large typographic introduction gives way to a readable academic record. Deep green fields, pale lime, lavender punctuation, and Archivo connect the expressive identity to compact publication, teaching, and CV rows. The system changes density with the reading task while retaining the same typography, edges, and link behavior.

This is a scan of the implemented system, not a record of a user-approved overall visual direction. “Scientific symposium” and the descriptive color names are provisional implementation language. The initial redesign authorization supplied no binding palette, typeface, approved comp, or standing workflow preference. Subsequent user corrections confirm objective academic language, matching PDF and website typography, and an ASCII/dither interpretation of the actual portrait with a dramatic assembly and pointer response. Research collaborators, prospective students, and scientific readers remain an inferred audience. Preserving the portrait's recognizable identity and accurately representing the academic record are durable constraints.

**Key Characteristics:**

- A single variable sans serif spans poster display, reading text, and compact metadata.
- Broad color fields and fine rules organize open rows without card chrome.
- Square actions, restrained icon movement, and visible keyboard focus carry interaction.
- Mobile layouts preserve the content order and shift supporting metadata above the record.
- Expressive portrait motion settles into a still, readable identity image.

The normative tokens above describe the current implementation. [PRODUCT.md](PRODUCT.md) owns product facts; the [surface brief](.impeccable/surfaces/academic-site.md) owns the homepage composition, candidate 4 / seed 17925912, and the unapproved decision reference. The implementation contract remains in [_layouts/academic.html](_layouts/academic.html). Primary extraction sources are [academic.css](assets/css/academic.css), [academic includes](_includes/academic/), [academic.js](assets/js/academic.js), [portrait.js](assets/js/portrait.js), and [cv-reader.js](assets/js/cv-reader.js). Desktop and mobile finish screenshots are in [.impeccable/review/](.impeccable/review/). The final fresh review disposition was **ship** after all three requested label-hierarchy corrections were resolved and recaptured. The final handoff reported 57 site checks, 11 portrait checks, 384 checked local links, and a 14-page CV with embedded Archivo.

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

**The Surface Contrast Rule.** Use the implemented light-surface and dark-surface text/focus pairings; lavender display punctuation is not a substitute for readable body text.

## Typography

**Display and body font:** locally hosted Archivo, falling back to Arial and sans-serif. **Citation font:** ui-monospace, falling back to monospace. The variable font supplies intermediate weights without adding a second display family. Headings balance their line breaks; body paragraphs have a maximum measure of 72ch.

The downloadable CV embeds static Archivo regular (400), bold (700), and italic (400), keeping the PDF and website in the same family. Matching the PDF typography to the website is a confirmed user preference; preserve it when regenerating the academic record.

The frontmatter hierarchy records the default desktop roles: display for the home identity, headline for interior page titles, section for publication section headings, title for publication names, body for prose, label for filter labels, action for buttons, and citation for BibTeX. This is an observed hierarchy, not a uniform mathematical scale. Introductory prose, articles, and compact academic records use their own reading sizes in the stylesheet.

Display type retains its tight tracking and line height at each breakpoint. Interior headings and mobile records become smaller without inheriting the home display treatment. Dates and years use tabular numerals. Metadata remains sentence case, and links are identifiable by placement, underlining, or a directional icon.

**The Reading Scale Rule.** Reserve poster-scale type for identity; maintain the smaller title, prose, and metadata roles when extending the academic record.

## Layout

The shared content wrapper centers at a maximum width of 1248px with the fluid gutter token on both sides. The header allows 1440px. General reading content narrows to 790px. Wide introductory and research sections use paired columns, while publication and CV pages pair a narrow supporting rail with a flexible record column. Publication rails start at 235px with a 65px gap; CV rails start at 210px with a 75px gap. Supporting rails are sticky on wide screens.

The stylesheet has responsive transitions at 1050px, 800px, and 560px, plus a large-display adjustment at 1600px. At 1050px, rails and column gaps contract. At 800px, the navigation becomes a disclosure, publication filters move above results, and the CV contents become a horizontally scrollable row. At 560px, paired content, publication records, and CV records stack; publication dates and types form a short horizontal line above their titles. Filters retain a two-column arrangement with a full-width search field. The PDF toolbar wraps and puts zoom on its own line.

Section spacing varies with density: the home reading areas have broad vertical space, while publication rows, CV records, and utility controls use the smaller extracted rhythm. Reuse the relevant existing pattern rather than applying one section gap everywhere. Page text, long links, and citations wrap within their content column; wide article tables and the PDF stage have local overflow handling.

Print styles remove site navigation and tools, use white paper and dark text, and avoid splitting academic records. Responsive values and print behavior live in the stylesheet; the sidecar records breakpoint metadata without introducing another spacing scale.

## Elevation & Depth

The implemented interface has no box shadows. Broad background changes, thin borders, spacing, and type establish depth. Citations sit on an inset sage field; white PDF paper rests on a muted stage without a fabricated shadow. The PDF toolbar is sticky, while desktop side rails retain their own reading position.

**The Flat Surface Rule.** Extend the existing tonal and ruled separation; do not add floating card shadows to record rows or controls.

## Shapes

Actions have square corners. The homepage portrait translates the supplied photograph into a dense raster field of ASCII glyphs and dither marks, preserving Daniel's recognizable face and pose. Its nearly 4:5 silhouette resolves into sparse marks at the shoulders, with the dark image ground composited into the green field using lighten blending. The artwork is contained proportionally, not cropped into a card. Fine rules divide content instead of rounded containers. Native select and input affordances remain intact. SVG icons use a consistent open stroke and directional geometry, rather than an icon font.

The portrait is [daniel-acuna-ascii.png](assets/images/daniel-acuna-ascii.png), derived from [the supplied photograph](assets/images/profile_pic.png). Its [adjacent provenance record](assets/images/daniel-acuna-ascii.png.json) records the exact prompt, source, dimensions, and rendering limitations. It is a raster interpretation, not editable ASCII text or scientific data.

## Components

### Buttons

The primary action is green on paper, the lavender action is used against the identity field, and the outline variant has a green border and transparent fill. Padding and color variants are normative in the frontmatter; the default minimum height is 48px, with smaller contextual text sizes in the mobile hero and compact controls in the PDF tools. Hover changes the background, and arrow icons move 3px horizontally. Disabled buttons retain their label and use 0.55 opacity with a default cursor.

Keyboard focus uses a visible 3px outline offset by 5px, switching to lavender against green. Button colors transition over 0.2s; icon movement takes 0.25s with the shared easing curve. Reduced-motion preference removes transitions and animation.

### Inputs / Fields

Publication search uses a bottom rule and an inline search icon; filters use native bordered selects with a 44px minimum height. Labels stay visible above fields. Search text and selections update the results count and URL parameters; the empty state offers a reset. The standalone site search uses a full-width outlined field and communicates loading failure in its status text. Do not substitute placeholder text for labels.

### Navigation

The main navigation uses lime text on green, with an underline for hover and the current page. At smaller widths, the Menu button controls a wrapping list; Escape closes it and returns focus. Without JavaScript, the main links remain visible. The CV format switch is a pair of links to real reading and PDF URLs, with an underline border and stronger weight identifying the current view.

### Publication and CV records

Publication rows are open, ruled records: year and format at the side, followed by linked title, authors, venue, optional summary, and textual topic/citation links. These links are not pill chips. Featured entries increase the title size and allow a short summary. BibTeX uses a native disclosure, a selectable code block, and copy status feedback. CV records pair a date with a title and supporting lines. Neither pattern has card chrome.

### Research topic browser

Research-area buttons are ruled text rows on lime. A stronger weight and visible arrow mark the selected topic through `aria-pressed`; inactive arrows remain hidden while retaining their space. Topic selection changes the adjacent evidence panel without scrolling the page. Its short reveal combines clipping and blur over 0.45s; reduced motion disables it. With JavaScript unavailable, all evidence panels remain readable and the topic controls are hidden.

### Teaching records and course sequence

Campus and homepage teaching records extend the ruled academic-row pattern: date or provider at the side, title and supporting information alongside, then a single column on mobile. The online specialization uses a square lime field with a descriptive heading, provider below it, summary, and an action beside a numbered three-course list. Its paired columns become one at 800px; padding contracts from 44px to 28px, then 25px by 22px at 560px. The course titles link directly to their destinations. Keep provider labels subordinate to the work they describe; omit redundant section labels when the content already provides the context.

### Animated portrait

The actual portrait assembles over 2.4 seconds from displaced character bands. Pointer movement creates a pronounced localized displacement and ripple that decays completely; the renderer stops requesting frames once the entrance and pointer response have settled. The text Replay portrait control restarts the entrance and works with keyboard, mouse, and touch. Touch movement itself does not drive the ripple, preserving page scrolling.

The WebGL canvas is a decorative enhancement over the semantic image. The original ASCII raster stays available with its alt text; reduced motion, absent JavaScript, unavailable WebGL, or a lost graphics context retain or restore the still image. Reduced motion and print suppress the animated layer. Offscreen and hidden-page states pause drawing, and canvas resolution is capped at twice the rendered size. This more dramatic motion is specific to the user-requested portrait; ordinary controls retain their short transitions.

### PDF reader

The lime toolbar groups page controls and zoom above a locally scrollable document stage. The status line communicates rendering, page count, and errors. Page navigation respects the first and last pages, the number field is bounded by the document, and fit-width zoom responds to resize. The rendered page has a selectable text layer. An iframe and direct file link preserve access when the enhanced reader cannot load; the text CV remains a separate route.

## Do's and Don'ts

### Do:

- **Do** reuse Archivo, the existing surface pairings, and the appropriate reading hierarchy.
- **Do** separate academic records with space and fine rules, keeping dates and source metadata legible.
- **Do** preserve visible focus, real destination links, reduced motion, and readable fallback content.
- **Do** keep the supplied portrait authentic and distinguish factual records from visual decoration.
- **Do** use factual academic labels and describe the research methods and subjects directly.

### Don't:

- **Don't** add rounded card shells or shadows to the implemented record patterns.
- **Don't** turn topic links into decorative badges or replace field labels with placeholders.
- **Don't** apply the homepage display scale to publication titles or CV records.
- **Don't** describe the provisional visual language, inferred audience, or decision mock as user-approved preferences.
- **Don't** replace objective research descriptions with corporate slogans or promotional claims.
