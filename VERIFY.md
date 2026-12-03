# Verification

| Check | Result |
| --- | --- |
| PNG | 1024 × 1024, 109,815 bytes, validated by Pillow 10.2.0. The cap is 1,048,576 bytes. |
| SHA-256 | `a690faab92b8b1acb6b9645ef549e3dc4f97588d999cf208ed55f7660eec7070` |
| Edition | 48 stories, 11 regions, 12 original scenes |
| Map and timeline | 14 numbered locations and 8 sourced entries |
| Determinism | Two `python3 draw.py` runs and `out/entry.png` had identical SHA-256 hashes and bytes. |
| Copy runner | `node --check main.ts` and `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts` passed under Node 24.22.1. A standalone copy from a fresh directory matched the source PNG. Separate fixtures triggered the byte and dimension warnings and copied successfully. The default path is `/output`. Node 22 was unavailable for an execution check. |
| Entry metadata | The first three `README.md` lines and the exact final footer match the spec. `.makefun/owner.json` contains the specified wallet. |

## Edition dates

All 48 labels use `REPORT_DATE = "3 DEC"`. The image footer describes this edition’s coverage. [CONTENT.md](CONTENT.md) records 3 December in the edition-date column and preserves earlier event and source dates in the summaries. Under the contest rule supplied in the spec, an event on 3 December qualifies, and an earlier event qualifies if it was first reported on 3 December.

Strict first-report eligibility remains unverified across the edition. Ukrinform had the Ukraine toll on 2 December, the UN assessment was released on 1 December, and Reuters reported the orbital test on 1 December. The contest page was inaccessible for independent confirmation of the rule wording. [Ukrinform toll report][ukrainian-toll] · [United Nations in Lebanon][lebanon-report] · [Reuters via Investing.com][orbital-report]

## Copy changes and 2025 contamination

The Senyar-era death and missing-person tolls were excluded from the 2026 edition. AP's regional tally is dated 2 December 2025. Xinhua's Sumatra update is dated Wednesday, 3 December 2025. The 2026 edition date fell on a Thursday. A scan of the story copy and rendered labels found none of the excluded tolls. [AP archive][ap-2025] · [Xinhua archive][senyar-archive]

| Story | Previous copy | v3 copy and source |
| --- | --- | --- |
| 04 | General Aceh flooding and receding waters | Retained with district-specific event dates. BNPB's 2 December 2026 report confirms receding waters in Pidie Jaya and Aceh Selatan. [BNPB][sumatra] |
| 05 | Heavy rain advisory issued | More than 150 mm forecast in parts of Sri Lanka's Northern Province. The bulletin was issued on 2 December and valid through 10 a.m. local time on 3 December. [Sri Lanka Department of Meteorology][sri-lanka] |
| 06 | Officials track water levels | Flooding affected 185 households in four districts in Surat Thani. The report dates to 2 December 2026. [Thai Royal Irrigation Department][thailand] |
| 08 | 100 feared dead at sea, with a sinking stated as fact | The IOM feared more than 100 deaths off Mauritania and was still verifying the circumstances. Its 2 December update appeared in AFP's coverage in the 3 December Kuwait Times. Reuters reported a capsizing on 1 December 2026. [AFP via Kuwait Times][boat-afp] · [Reuters][boat-reuters] |
| 13 | Duplicate boat departure near Dakar in Africa | Moscow urged Britain and other countries to withdraw diplomats from Ukraine on 2 December. Reuters coverage appeared on 3 December. The story moved into Europe under ID 13, which matches the Moscow dot and key. [Reuters via The Queenslander][moscow] |
| 14 | Three schoolchildren killed | At least two children were killed in the 2 December 2026 Bannu bombing. Xinhua reported two children among the dead and Reuters reported three. [Xinhua][bannu-xinhua] · [Reuters][bannu-reuters] |
| 31 | 274 displaced in Perak | Perak flood shelter numbers rose from 247 in the morning to 274 by 4 p.m. local time on 2 December 2026. [Bernama][malaysia] |

The Ankara embassy item is #11 in the grid. Anadolu and Syria's state news agency confirm the reopening on 2 December 2026. The earlier Turkish embassy reopening in Damascus was a separate event in 2024. #10 is the Gaza medical evacuation pledge, reported on 1 December 2026. [Anadolu on Ankara][ankara] · [SANA][sana] · [Anadolu on Damascus][damascus] · [Euronews][gaza]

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

I inspected the final PNG at native resolution. Shortened grid copy fits on one line. The map key now identifies Aceh and Surat Thani, and the Surat Thani circle was offset to keep it clear of nearby circles. The closest pair of circle edges has 1.9 pixels of clearance. All 45 grid headlines, text bounds, overlap checks and the two 15:00 labels passed. The minimum contrast among eight representative text and background pairs was 5.96:1.

## Sources

AFP, Anadolu, AP, AWS, Axios, Bernama, BNPB, City of Kharkiv, DocuSign, Dollar General, DVB, ESA, Euronews, Kroger, Kuwait Times, Kyiv Independent, New York Fed, OHCHR, Reuters, SBS, Sri Lanka DMC, Tesla, Thai Royal Irrigation Department, UiPath, Ukrinform, Xinhua and Yonhap. [CONTENT.md](CONTENT.md) links the reports.

[ap-2025]: https://www.khaosodenglish.com/news/international/2025/12/02/more-than-1300-dead-from-floods-in-indonesia-sri-lanka-and-thailand-as-rescue-efforts-intensify/
[senyar-archive]: https://english.news.cn/20251203/abb0fe7ad2934f7588088f363f2337e2/c.html
[sumatra]: https://bnpb.go.id/berita/perkembangan-situasi-dan-penanganan-bencana-di-tanah-air-per-2-desember-2026
[sri-lanka]: https://www.dmc.gov.lk/images/dmcreports/Heavy_Rain_Advisory_Report_at_2230hrs__1796233938.pdf#page=9
[thailand]: https://water.rid.go.th/flood/news/%E0%B8%AA%E0%B8%96%E0%B8%B2%E0%B8%99%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B8%93%E0%B9%8C%E0%B8%99%E0%B9%89%E0%B8%B3%E0%B8%9C%E0%B8%B9%E0%B9%89%E0%B8%9A%E0%B8%A3%E0%B8%B4%E0%B8%AB%E0%B8%B2%E0%B8%A3%202%20%E0%B8%98.%E0%B8%84.69.pdf#page=47
[boat-afp]: https://kuwaittimes.com/uploads/pdf/2026/12/03/kt_pdf-20261203-1.pdf#page=7
[boat-reuters]: https://new.streetinsider.com/Reuters/At%2Bleast%2B100%2Bmigrants%2Bdie%2Bas%2BSenegal%2Bboat%2Bsinks%2Boff%2BMauritania/27418518.html
[moscow]: https://theqldr.com.au/international-news/2026/12/03/ukraine-1891/
[bannu-xinhua]: https://english.news.cn/20261202/d9a3b1b284884272b40da0bafb9be18a/c.html
[bannu-reuters]: https://www.streetinsider.com/Reuters/Three%2Bchildren%2Bkilled%2Bin%2Bblast%2Bin%2BPakistan%2C%2Bauthorities%2Bsay/27424419.html
[malaysia]: https://web26.bernama.com/en/general/news.php?id=2642806
[ankara]: https://www.aa.com.tr/tr/gundem/suriyenin-ankara-buyukelciligi-14-yil-aradan-sonra-faaliyetlerine-basladi/4145526
[sana]: https://sana.sy/en/syria/2363899/
[damascus]: https://www.aa.com.tr/en/middle-east/turkish-embassy-in-damascus-resumes-operations-after-12-years/3424711
[gaza]: https://www.euronews.com/2026/12/01/seven-european-countries-seek-to-evacuate-hundreds-of-children-from-gaza-for-treatment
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
