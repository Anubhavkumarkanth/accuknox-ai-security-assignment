# UPI Pulse

- Live site: https://anubhavkumarkanth.github.io/upi-pulse/
- Code: https://github.com/Anubhavkumarkanth/upi-pulse

## Why it is hard

1. Trust in the AI's answers was difficult to establish. Since the AI generates the SQL on its own, each query required inspection prior to execution.
2. A gap emerged in that initial check. The AI was able to insert its own numeric value into the query, such as (99.0 AS td_pct, which then appeared as genuine data. Requiring every column to read from the table is now the rule, yet (td_pct * 0 + 99) still passes through, so the problem is not fully fixed.
3. Testing involved 30 normal questions and 16 trick questions. All 30 normal ones were answered correctly while 14 of the 16 trick ones were refused; the 2 it answered incorrectly were published as well.