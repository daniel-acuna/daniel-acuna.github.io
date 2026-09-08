# Media coverage

Updated September 8, 2026. `_data/media.json` is the shared source for news links on paper pages, publication listings, homepage studies, and both CV formats. It currently contains 22 articles: 19 associated with six papers and three general interviews or mentions retained from the source CV. Eleven articles cover the questionable-journals study.

Each record has an outlet, the article's displayed headline, a direct article URL, a year, and a coverage kind. `paper_id` is optional: a general interview should not be attached to an individual paper merely because the subjects overlap. The two Nature articles about the 2018 image-reuse study are distinguished by year in compact outlet lists. University news and syndicated university news are labeled in the full lists.

## Verification and corrections

- The questionable-journals study is linked by Science, Nature, The Scientist, Chemistry World, Physics World, Technology Networks, The Register, Digital Journal, CU Boulder Today, ScienceDaily, and Neuroscience News. The publisher articles identify the study by title, authors, or DOI `10.1126/sciadv.adt2792`.
- Nature's current headline is “Hundreds of suspicious journals flagged by AI screening tool,” rather than the earlier headline recorded in the CV. ScienceDaily's current headline is “AI exposes 1,000+ fake science journals.” The links use the current article titles.
- The Technology Networks interview is “AI Helps Spot 1,000 ‘Questionable’ Journals.” The unrelated ASMS ligand-identification title in the historical source CV is not used.
- Nature's 2018 duplication-detector article cites the image-reuse preprint (`10.1101/269415`). Its 2020 Elisabeth Bik feature also describes and cites that study. The 2021 New Yorker interview and the two other 2020 Nature news items remain general coverage in the CV because a specific paper association was not established.
- The Nature Machine Intelligence editorial discusses the neuromatch matching algorithm and names Acuña and Achakulvisut. The 2024 Nature Index feature cites the academia/industry study (`arXiv:2401.10268`).
- The Nature Asia English highlight URL formerly on the site returns HTTP 404. The available Japanese publisher page retains the English headline and the mentorship paper DOI (`10.1038/s41467-018-07034-y`); its language is labeled in the full list.
- The 2018 Nature Index feature describes the 2012 scientific-success formula. The Chronicle's original September 12, 2012 article and the Phys.org reproduction of Northwestern University's release also cover that paper. These replace the old Scribd pointer with original outlet links.
- The historical source CV's unitemized interview list is retained in `docs/content-sources/cv-2026-02-01.txt`. Outlet names without an identified article are not promoted into invented news links. Old podcast URLs that could not be verified are not added.

Direct HTTP checks returned 200 for 19 of the 22 URLs. Science, The Scientist, and Technology Networks reject automated requests with HTTP 403; their article identities and paper associations were checked through indexed article text and linked publisher/university records. These responses are not treated as evidence that the articles are dead. Some articles require a subscription. Nature's cookie-error query parameters are deliberately excluded from the stored URLs. The Register's older article URL redirects successfully to its current article route.

## Maintenance and checks

Add the original article URL, not an outlet homepage or search results page. Confirm the paper relationship before setting `paper_id`. Run `npm run build:cv` and commit the PDF; GitHub Pages does not run the Python builder. The development watcher also watches the media data file.

`scripts/check_media.py` checks that the same destinations appear in paper pages, the publication archive, CV citations, the full CV media list, and PDF URI annotations. It checks the embedded PDF's clickable links at fit width and 125% zoom, keyboard access, actual navigation, and desktop/mobile/intermediate layouts. `scripts/check_cv_reader.py` derives the expected page count from the generated PDF so adding CV content preserves its continuous-reader check.

HTML media clicks use the existing `paper_resource_click` event with `resource_type=media` and the associated `paper_id`. General CV interviews without a paper association rely on GA4's existing outbound-link measurement. The PDF preview renders the document's own URI annotations as native links.
