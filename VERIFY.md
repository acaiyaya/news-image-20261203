# Verification

| Check | Result |
| --- | --- |
| PNG | 1024 × 1024, 110,385 bytes, validated by Pillow 10.2.0. The cap is 1,048,576 bytes. |
| SHA-256 | `dce0b8e8365f95ecd39adc323e42f057fc7d5cd37bbda880562eeceee9b26ef3` |
| Edition | 48 stories, 11 regions, 12 original scenes |
| Map and timeline | 14 numbered locations and 8 sourced entries |
| Determinism | Two `python3 draw.py` runs and the runner copy had identical SHA-256 hashes and bytes. A fresh directory containing only the source inputs and runner reproduced the same PNG. |
| Copy runner | `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts` passed under Node 24.22.1 in the repo and the fresh directory. Node 22 was unavailable for a separate check. |

## Edition dates

All 48 labels use `REPORT_DATE = "3 DEC"`. The image footer describes this edition’s coverage. [CONTENT.md](CONTENT.md) records 3 December in the edition-date column and preserves earlier event and source dates in the summaries. Under the contest rule supplied in the spec, an event on 3 December qualifies, and an earlier event qualifies if it was first reported on 3 December.

I could not verify eligibility under that rule for all 37 entries carried over from 1–2 December. Some first reports demonstrably precede 3 December. Ukrinform had the Ukraine toll on 2 December, the UN assessment was released on 1 December, and Reuters reported the orbital test on 1 December. I could not independently open the contest page to check the rule wording. [Ukrinform toll report][ukrainian-toll] · [United Nations in Lebanon][lebanon-report] · [Reuters via Investing.com][orbital-report]

## Timeline verification

| Event | Time in the source | 3 December UTC |
| --- | --- | --- |
| Kharkiv mourning | 3 December local calendar day, [city order][mourning] | All day local |
| Kroger call | 08:00 EST, [Kroger][kroger] | 13:00 |
| US jobless claims | 08:30 EST, [New York Fed][fed] | 13:30 |
| ISM Services index | 10:00 EST, [New York Fed][fed] | 15:00 |
| US factory orders | 10:00 EST, [New York Fed][fed] | 15:00 |
| AWS Technical Innovations Keynote | 08:30 PST, [AWS keynote schedule][aws] and [Amazon’s time zone note][amazon] | 16:30, corrected from 16:00 |
| Tesla annual meeting | 15:00 CST, [Tesla proxy][tesla] | 21:00 |
| DocuSign call | 17:00 EST, [DocuSign][docusign] | 22:00 |

All eight entries were retained. The times describe the published schedule.

## Legibility

I inspected the final PNG at native resolution. The map’s numbered circles grew from 19 to 23 pixels across and three labels moved to clear adjacent markers. The key columns stay aligned. The Lebanon illustration uses gold scales on a deep teal field at 6.94:1 contrast. The two 15:00 labels have 91 pixels between them and share a ringed marker on the clock. All 45 grid headlines fit on one line. Text bounds and overlap checks passed. The minimum contrast among eight representative text and background pairs was 5.96:1.

## Sources

AFP, Anadolu, AP, AWS, Axios, Bernama, BNPB, City of Kharkiv, DocuSign, Dollar General, DVB, ESA, Euronews, Kroger, Kuwait Times, Kyiv Independent, New York Fed, OHCHR, Reuters, SBS, Sri Lanka DMC, Tesla, Thai Royal Irrigation Department, UiPath, Ukrinform, Xinhua and Yonhap. [CONTENT.md](CONTENT.md) links the reports.

[ukrainian-toll]: https://www.ukrinform.net/rubric-ato/4191070-russian-attacks-kill-24-people-across-ukraine-more-than-90-injured.html
[lebanon-report]: https://lebanon.un.org/en/node/98642
[orbital-report]: https://www.investing.com/news/world-news/exclusivechina-tested-new-space-weapon-in-orbit-in-october-sources-say-5059178
[mourning]: https://city.kharkiv.ua/documents/vazlivi-dokumenti/pro-ogolosennia-dnia-zalobi-3
[kroger]: https://ir.kroger.com/events-and-presentations/events/event-details/2026/Q3-2026-Earnings-Call-2026-8wDFDp10Qw/default.aspx
[fed]: https://www.newyorkfed.org/research/calendars/i-dec26.html
[aws]: https://aws.amazon.com/events/reinvent/sessions/keynotes/
[amazon]: https://www.aboutamazon.com/news/aws/what-is-aws-reinvent
[tesla]: https://ir.tesla.com/_flysystem/s3/sec/000110465926116700/tm267596-1_def14a-gen.pdf#page=96
[docusign]: https://investor.docusign.com/news-and-events/press-releases/news-details/2026/Docusign-to-Announce-Third-Quarter-Fiscal-2027-Financial-Results-on-December-3-2026/default.aspx
