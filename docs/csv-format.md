# CSV format

The analyzer expects a UTF-8 CSV file with a header row and these four columns:

| Column | Meaning | Example |
|---|---|---|
| date | Day of the expense, `YYYY-MM-DD` | 2026-11-03 |
| category | Free text, stored in lower case | food |
| description | Short note | Groceries |
| amount | Non-negative number, `.` as decimal separator | 2010.75 |

Extra columns are ignored. The first invalid row stops the run with a message that names the line number.
