# Helpdesk SLA Analysis

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Calculates SLA breach duration and aggregate compliance from response-time observations.

## Quick start
Python 3.11+; standard library only.

```bash
python sla_analysis.py 72 60
python -m unittest discover -s tests
```

## Limitations
Does not connect to a live helpdesk or calculate business-hour calendars.

All examples are synthetic.
