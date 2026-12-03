# Verification

| Check | Result |
| --- | --- |
| PNG | 1024 × 1024, 111,182 bytes, validated by Pillow 10.2.0 |
| SHA-256 | `bf08015e3042d6a46a904253caeb580e8b14469daf5426b7e37d22fe75249f7b` |
| Edition | 48 stories, 11 regions, 12 original scenes |
| Map and timeline | 14 numbered locations and 8 dated schedule entries |
| Determinism | Two fresh renders and the runner copy matched byte for byte |
| Copy runner | Node 24.22.1 passed the copy check and eight runner cases. Node 22 was unavailable here. |

I inspected the final PNG at native resolution. Shorter headlines fit the single-line grid, the Lebanon heading fits two lines, and added space keeps summaries and illustration labels clear of adjacent lines. The renderer checks text bounds and overlap. Eight representative text and background pairs had a minimum contrast ratio of 5.96:1.

The data checks rejected 342 malformed or oversized inputs. Another 24 fixtures with shuffled rows and mixed newline conventions produced identical pixels. A fresh directory reproduced the PNG and runner output.

## Sources

AFP, Anadolu, AP, AWS, Axios, Bernama, BNPB, City of Kharkiv, DocuSign, Dollar General, DVB, ESA, Euronews, Kroger, Kyiv Independent, New York Fed, OHCHR, Reuters, SBS, Sri Lanka DMC, Tesla, Thai Royal Irrigation Department, UiPath, Ukrinform, Xinhua and Yonhap. [CONTENT.md](CONTENT.md) links the reports.

The file records 11 entries dated 3 December, including scheduled events. The other 37 entries carry their 1–2 December dates. I could not confirm a 3 December first report or event for each of those earlier entries. The supplied cyclone tolls trace to 2025 and were replaced with dated 2026 flood coverage from the same countries. The Zaporizhzhia brief uses the lower toll confirmed by Ukrinform.

## Git

The workspace’s `.git` directory is read-only. The local commit was made in a temporary repository and exported as a Git bundle. No push was performed.
