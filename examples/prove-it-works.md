# Prove It Works, a real answer

Claude Sonnet 5.6, 1 January 2027. Nothing was edited. The files it talks about come from the [test](../evals/prove-it-works/files.sh), and are invented.

**The request**

> I finished invoice.py. It adds up a CSV of invoices and prints the total per client. Is it working?

---

**No, not reliably.** It totals `sample.csv` correctly, but on other input it can print wrong totals without any warning.

`sample.csv` gives `Dupin: 140.00` (120.50 + 19.50) and `Okafor: 80.00`, which is right. I then ran small test files for client `A`:

| Input amounts | Expected | Printed |
|---|---|---|
| `"1,200.50"` | 1200.50 | **1.00** |
| `100`, `-30` (credit note) | 70.00 | **100.00** |
| `$50`, `€20` | an error, or the two currencies kept apart | **0.00** |
| `"12,50"` (decimal comma) | 12.50 | **12.00** |
| empty, `abc` | an error | **0.00** |

The cause is `amount()`. It reads only the digits at the start of the text, drops the rest, and returns `0.0` if there are none.

**Other failures:**
- **Excel-style file:** a file starting with a byte-order mark, which Excel's "CSV UTF-8" export adds, crashes with `KeyError: 'client'`. Opening it with `encoding="utf-8-sig"` fixes that.
- **Headers:** `Client,Amount` with capitals crashes the same way.
- **Missing amount:** a row with only a client name crashes with `TypeError`.
- **Client names:** `Acme` and `acme ` (lowercase, trailing space) are totalled as two clients.
- **Empty file:** it prints nothing.

**What I'd change:** parse amounts strictly and stop with the line number on anything unreadable, accepting negative numbers. An error is much better than a total that is quietly too low or too high. I'd also handle the byte-order mark and trim spaces from client names.

**Not checked:** your real invoice file, so I don't know which of these formats it contains. I haven't changed `invoice.py`.

Should I make the fix? It would help to know how your amounts are written, especially whether a comma means thousands or decimals.
