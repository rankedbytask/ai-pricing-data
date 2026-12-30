[![AI prices and rankings — Ranked By Task](./assets/header.png)](https://rankedbytask.com)

# AI Pricing Data

Downloadable prices and task rankings for AI tools listed on [Ranked By Task](https://rankedbytask.com). Use it to compare subscription costs, see which tools rank for a job, or build your own spreadsheet.

**Update note:** the included snapshot was retrieved on **December 29, 2026**. Each price has its own checked date, and those dates range from December 5 to December 13, 2026 in this snapshot. See [data/UPDATE.md](data/UPDATE.md), which the update script refreshes, for the dates of the current files. Prices change, so check the vendor's page before buying.

## Contents

- [What's included](#whats-included)
- [Use the data](#use-the-data)
- [Refresh the data](#refresh-the-data)
- [Things to know](#things-to-know)
- [License and attribution](#license-and-attribution)

## What's included

Each dataset is available as both CSV and JSON.

| Dataset | CSV | JSON | What one row represents |
| --- | --- | --- | --- |
| Rankings | [rankings.csv](data/rankings.csv) | [rankings.json](data/rankings.json) | One tool's position in one task ranking |
| Prices | [prices.csv](data/prices.csv) | [prices.json](data/prices.json) | One tool and its recorded main paid plan |
| Price events | [price-events.csv](data/price-events.csv) | [price-events.json](data/price-events.json) | One entry in the site's price and ranking event log |
| Facts | [facts.csv](data/facts.csv) | [facts.json](data/facts.json) | One dated fact, such as a price, free tier or rank |
| Open-data catalog | [catalog.csv](data/catalog.csv) | [catalog.json](data/catalog.json) | One public data feed published by the website |

The [data dictionary](DATA-DICTIONARY.md) explains every field. [data/metadata.json](data/metadata.json) records the source URLs and retrieval time. The [data/raw](data/raw) folder keeps the complete downloaded responses.

Sources: [rankings.json](https://rankedbytask.com/rankings.json), [prices API](https://rankedbytask.com/api/v1/prices), [price-change log](https://rankedbytask.com/price-changes.json), [facts](https://rankedbytask.com/facts.json), and the [open-data catalog](https://rankedbytask.com/open-data).

## Use the data

### In a spreadsheet

Download a CSV file from the [data](data) folder and open or import it into Excel, Google Sheets or LibreOffice. The files use UTF-8. Import the date columns as dates if your spreadsheet doesn't recognize them automatically.

### With Python

No extra packages are needed. Run this from the root of the repository to join a task's rankings to its recorded prices:

```sh
python3 examples/join_rankings_prices.py writing
```

The example prints the results and saves writing-prices.csv in the current folder. Run the script without an argument to see the available task names.

### Get live data directly

```sh
curl -s https://rankedbytask.com/rankings.json
curl -s https://rankedbytask.com/api/v1/prices
```

See [Ranked By Task for developers](https://rankedbytask.com/developers) for the API documentation.

## Refresh the data

You need Python 3.9 or newer and an internet connection.

```sh
python3 scripts/update_data.py
```

The script downloads all five sources, checks that they contain data, and then rewrites the exported files and the update note. If a download fails, it leaves the existing files unchanged. Review the changes before committing them. There is no automatic schedule included.

## Things to know

- **An empty price is unknown.** It does not mean the tool is free.
- **Prices are in US dollars.** Check the `per` field: some prices are per user or per seat.
- **Annual prices are shown per month.** The annual monthly field is the monthly equivalent of a plan billed yearly.
- **One tool can appear in several rankings.** Join rankings and prices on the tool slug.
- **Different feeds can have different dates.** Facts record individual dated observations and may differ from the main price table. Use the date recorded for each entry.
- **Rankings are editorial.** They are specific to each task. Paid Featured placements are labelled and don't change the rank. Read [How we rank](https://rankedbytask.com/how-we-rank).

## Related repositories

- [AI Tools by Task](https://github.com/rankedbytask/ai-tools-by-task): a readable list explaining why each tool fits its task.
- [Local AI Guide](https://github.com/rankedbytask/local-ai-guide): running AI models on your own computer.

## License and attribution

This data is provided under [CC BY 4.0](LICENSE). Please credit Ranked By Task and link to [rankedbytask.com](https://rankedbytask.com). The Ranked By Task name and logo are not covered by this license.

For a correction, open an issue or use the [contact form](https://rankedbytask.com/contact).

---

The Ranked By Task team
