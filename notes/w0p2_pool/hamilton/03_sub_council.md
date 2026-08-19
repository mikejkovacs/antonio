# FINDER 03 — SUB-FINDER: Hamilton council & committee reports

STATUS: IN PROGRESS (file written early as host-sleep insurance; will be re-saved as work proceeds)

## KEY TOOLING BREAKTHROUGH (record this even if I die here)

**Hamilton's eScribe meeting archive is fully machine-readable via an undocumented ASP.NET page method.**

```
POST https://pub-hamilton.escribemeetings.com/MeetingsCalendarView.aspx/PastMeetings?Year=YYYY
Content-Type: application/json; charset=utf-8
Body: {"type":"<MEETING TYPE NAME AS PLAIN ENGLISH STRING>","pageNumber":1}
```

CRITICAL: the `type` field is the **plain-English committee name** (e.g. `Emergency and Community Services Committee`),
NOT the `value="13*e8848d17-..."` option value and NOT the `data-id="mt-13-13*..."` value.
Both GUID forms return `{"Meetings":[],"TotalCount":0}` — a silent empty, not an error.

Response gives per-meeting: `Id` (GUID), `DateShort`, and `MeetingLinks[]` containing
`/FileStream.ashx?DocumentId=NNNNNN` (merged agenda PDF) and
`/Meeting.aspx?Id=<GUID>&Agenda=Merged&lang=English` (HTML agenda — item titles + per-report links).

Other endpoints found in the page JS: `/MeetingsCalendarView.aspx/GetCalendarMeetings`,
`/MeetingsCalendarView.aspx/AgendaItemConflictsGetAll`.

Committee list (option values, org GUID `e8848d17-2f1b-4299-a54e-2cdc8e473244`) includes:
Emergency and Community Services Committee (13), General Issues Committee (Budget) (43),
Board of Health (Hamilton) (241), Advisory Committee for Persons with Disabilities (22),
Accessibility Committee for Persons with Disabilities (227), Grants Sub-Committee (50),
Audit Finance and Administration Committee (14).

(more to follow)
