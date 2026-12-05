# Helpdesk Ticketing and SLA Dashboard

![Which ticket missed its SLA? Compare response time with the ticket target and report minutes over the limit. ticket: H1   ·   breach minutes: 12](assets/project-illustration.jpg)

**Portfolio project #38**  
**Target roles:** Cloud & Technical Support  
**Suggested stack:** SQL, Power BI

## Status
The runnable example below demonstrates one part of the proposed stack using Python and SQLite.

## Data and security
Use synthetic or authorized data only. Keep API keys in environment variables and do not commit credentials or personal/confidential data.

## Worked example

Measure response time against ticket SLA. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
ticket | breach_minutes
H1 | 12
H2 | 0
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
