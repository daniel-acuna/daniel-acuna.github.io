# Research discovery and engagement

Configured and inspected in Chrome on September 8, 2026. This is repository documentation, excluded from the website build.

## Collection

GA4 property **acuna.io - GA4**, property ID `391666390`, web measurement ID `G-2SWWB5NCBV`.

Enhanced measurement now has **Page views, Outbound clicks, and File downloads** enabled. Other optional enhanced measurements were not enabled.

The production site additionally sends:

| Event | Trigger | Parameters |
| --- | --- | --- |
| `citation_copy` | Clipboard write succeeds | `paper_id` |
| `paper_resource_click` | A catalog resource link is clicked | `paper_id`, `resource_type` |

Both parameters are registered as **event-scoped custom dimensions**, named **Paper ID** and **Resource type**. Paper IDs are stable catalog IDs, independent of titles or URLs. Resource types include `pdf`, `code`, `dataset`, `demo`, `preprint`, `publication`, `lab`, `bibtex`, and `media`. HTML news links attached to a paper use `media`; general interviews without a paper association use the existing outbound-click measurement.

Downloads and outbound events measure intent to retrieve a resource. They do not establish that a file finished downloading or that the visitor later cited the work. A citation copy is also an engagement proxy, not a scholarly citation. Automatic `file_download` and custom `paper_resource_click` can describe the same click; do not sum them as separate people or downloads.

New custom dimensions generally need [24–48 hours before reporting is available](https://support.google.com/analytics/answer/14240153?hl=en). Historical events cannot supply the newly added paper identifiers. Local checks block Google collection; production verification produces a small number of test events on September 8.

## Monthly review

1. In **Explore → Free form**, import **Paper ID**, **Resource type**, **Event name**, **Country**, and **Session source / medium**. Add **Event count** and **Total users** as metrics.
2. Put Paper ID in rows and Event name in columns. Filter Event name to `citation_copy` and `paper_resource_click`. Use Resource type to isolate PDF, code, data, or BibTeX interest.
3. Exclude Session source / medium exactly matching `trafficheap.cc / referral`. Compare equal date ranges and inspect unexpected new source/hostname/title combinations before interpreting growth.
4. For visitors from China, add **Country exactly matches China**. For pages rather than actions, use **Reports → Engagement → Pages and screens**, the same country filter, and Page path and screen class.
5. In [Search Console performance for acuna.io](https://search.google.com/search-console/performance/search-analytics?resource_id=sc-domain%3Aacuna.io), inspect **Queries** and **Pages**. Compare paper-title and research-topic queries with name queries. Inspect impressions, clicks, CTR, and position together. Queries omitted for privacy mean visible query rows need not add up to the overall totals. [Report documentation](https://support.google.com/webmasters/answer/7576553?hl=en).

## Traffic quality finding

For August 11–September 7, GA4 reported **309 views, 234 active users, and 958 events**. The source `trafficheap.cc / referral` accounted for **108 views, 99 active users, and 351 events**: 99 views under the page title `trafficheap.cc`, plus nine under the real About-page title.

The suspicious-title events reported hostname **acuna.io**. A hostname allowlist alone would therefore retain them. The unrelated title, referral source, and concentrated activity are consistent with referral spam; the report does not prove whether requests reached the actual website or were submitted directly to Analytics.

A reversible **report filter** was applied: **Session source / medium does not exactly match `trafficheap.cc / referral`**. After clearing the table search, the report showed **201 views, 135 active users, and 607 events**. This removes the known source from that report; it does not certify the remaining traffic as human. Raw collection, history, and country availability remain intact. No permanent collection filter or unwanted-referral attribution rule was added.

The exclusion is in the open Chrome report. Reapply it using **Add filter** when opening a fresh report, or use the same exclusion in an exploration. It is not a property-wide default.

## Search baseline

Search Console's three-month range, **June 7–September 6, 2026**, showed **33 clicks, 3.34K impressions, 1% CTR, and average position 12.2**. The homepage received 28 clicks and 1,703 impressions. The CV PDF received 857 impressions and zero clicks.

Visible queries included `daniel acuña` (2 clicks / 64 impressions), `daniel acuna` (1 / 81), `daniel acuna cu boulder` (0 / 53), and the exact claim-extraction paper title (0 / 28). These observations support measuring whether the new individual paper pages improve research-specific discovery; they do not establish a future citation effect.

The machine-readable observations are in `docs/content-sources/research-engagement-baseline-2026-09-08.json`.

## Publication maintenance

The 72 local paper pages and their individual BibTeX files are generated by `npm run build:papers` from `_data/publications.json`. Commit the generated files because GitHub Pages builds Jekyll directly. Every paper is included in the site search and sitemap. Each page has a canonical URL and Highwire citation metadata for the available bibliographic fields.

Fourteen records currently include verified original abstracts with source/license attribution. Other records show a distinct summary where one exists and link to the original publication; absent abstracts are not reconstructed. This release also imported the licensed abstract for the 2026 gender-divide article from its Crossref record. Citation metadata alone does not guarantee [Google Scholar inclusion](https://scholar.google.com/intl/en/scholar/inclusion.html). External PDF links are exposed to readers; they are not mislabeled as same-directory `citation_pdf_url` metadata.

Thirty-three active PDF/code/data/demo/preprint links appear across 27 records. The retired `rev0.ai` demo returned HTTP 404 and is retained as inactive metadata. The Science Advances PDF now points to the corrected open-access Europe PMC copy. Some publishers reject automated link checks with 403 responses; those responses are not treated as proof of a dead link.

The three homepage figures use their original scientific colors and labels. Credits and licenses are visible beside each image; provenance lives in `.impeccable/research-assets-manifest.json` and the image sidecars. The questionable-journals figure uses the published correction.
