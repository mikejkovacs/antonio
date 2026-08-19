# Hamilton — FINDER 05 (local news + council/staff reports) — hunt record

STATUS: IN PROGRESS (2026-08-19). Re-saved as I go.

## Method that worked (confirming the task's measured facts)
- eScribe JSON API confirmed working exactly as briefed. `POST
  https://pub-hamilton.escribemeetings.com/MeetingsCalendarView.aspx/PastMeetings?Year=YYYY`
  with `{"type":"<plain-English committee name>","pageNumber":1}`.
- **NEW METHOD FACT (mine): the full committee-name list is enumerable.** `GET
  https://pub-hamilton.escribemeetings.com/?Year=2026` returns the calendar page whose
  `<option>` elements are the exact plain-English committee names the API wants — 130 of
  them. This removes the guess-the-name failure mode entirely. Regex: `<option[^>]*>([^<]+)</option>`.
- **NEW METHOD FACT (mine): the HTML merged agenda is a far cheaper index than the PDF.**
  `GET /Meeting.aspx?Id=<GUID>&Agenda=Merged&lang=English` → ~128KB HTML that strips to
  ~150 lines of plain text containing every item number, item title, report number
  (HSC/BOH/PW/GRA…) and attachment filename. 115 agendas fetched in one threaded pass.
  Only then fetch the PDFs that the titles justify.

## Committee-years pulled (meeting counts as returned by the API)
| Committee | 2024 | 2025 | 2026 |
|---|---|---|---|
| Emergency and Community Services Committee | 19 | 15 | 10 |
| Accessibility Committee for Persons with Disabilities | 11 | 12 | 8 |
| Advisory Committee for Persons with Disabilities | **1** | 0 | 0 |
| Board of Health (Hamilton) | 0 | 6 | 7 |
| Public Health Committee | 12 | 0 | 0 |
| Grants Sub-Committee | 5 | 4 | 2 |
| General Issues Committee (Budget) | 11 | 11 | 9 |
| Board of Health *(bare name)* | 0 | 0 | 0 |
| Accessible Transit Services Review Sub-committee | 0 | 0 | 0 |
| Housing and Homelessness Advisory Committee | 0 | 0 | 0 |
| Healthy and Safe Communities Committee | 0 | 0 | 0 |

**Empty results are informative here, not failures**: the zero rows for "Board of Health"
(bare), "Accessible Transit Services Review Sub-committee", "Housing and Homelessness
Advisory Committee" and "Healthy and Safe Communities Committee" are names that exist in the
site's own dropdown but have no meetings in 2024–2026 — i.e. **dormant or historical
committees**, confirmed against the enumerated dropdown, not guessed. The disability-committee
and health-committee zeros are RENAMES, recorded as findings.

## In progress
- Fetching the PDFs justified by the agenda titles.

## Tool calls so far: ~12
## Sub-agents so far: 0
## Out of WebSearch: NO (0 WebSearch calls used so far — the eScribe route needed none)
