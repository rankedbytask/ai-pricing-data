# Data dictionary

All files are UTF-8. In JSON, an unknown or unrecorded value is `null`. In CSV, it is an empty cell. Dates use YYYY-MM-DD. Each JSON file in the main data folder is an array of objects with the same fields as the corresponding CSV file.

If a CSV text value begins with =, +, - or @, the export script prefixes it with an apostrophe to prevent spreadsheet programs from treating it as a formula. JSON values remain unchanged.

## rankings.csv and rankings.json

Source: [rankings.json](https://rankedbytask.com/rankings.json)

| Field | Type | Meaning |
| --- | --- | --- |
| task_slug | string | Identifier for the task, such as video. |
| task_name | string | Task name as shown on the website. |
| rank | integer | Editorial position within that task; 1 is the highest. |
| tool_name | string | Name of the tool. |
| tool_slug | string | Identifier taken from the end of the tool's website URL; join key to prices. |
| tool_url | string | Tool page on Ranked By Task. |
| task_url | string | Task ranking page on Ranked By Task. |

## prices.csv and prices.json

Source: [prices API](https://rankedbytask.com/api/v1/prices). The site describes this feed as the main paid individual plan for each ranked tool.

| Field | Type | Meaning |
| --- | --- | --- |
| tool_name | string | Name of the tool. |
| tool_slug | string | Tool identifier. |
| plan | string or null | Name of the recorded plan. |
| monthly_usd | number or null | Recorded price in US dollars for monthly billing. |
| annual_monthly_usd | number or null | Recorded monthly equivalent in US dollars when billed yearly. |
| per | string or null | Billing unit when recorded, such as user or seat. Null means the source did not specify a unit. |
| checked | date or null | Date the source records for checking this price. |
| pricing_url | string or null | Vendor's pricing page. |
| note | string or null | Additional pricing conditions recorded by the site. |
| page_url | string | Tool page on Ranked By Task. |
| ranking_url | string | Related ranking page on Ranked By Task. |

## price-events.csv and price-events.json

Source: [price-changes.json](https://rankedbytask.com/price-changes.json)

| Field | Type | Meaning |
| --- | --- | --- |
| id | string | Event identifier. |
| date | date | Date of the event. |
| type | string | Event type. In the initial snapshot, every event is `price-recorded`, meaning a price was logged, not that it changed. |
| slug | string | Tool identifier. |
| name | string | Tool name. |
| summary | string | Description of the event. |
| source | string | Source category recorded by the site. |
| reviewUrl | string | Tool page on Ranked By Task. |
| pageUrl | string | Related page, often the tool's entry in the price table. |

## facts.csv and facts.json

Source: [facts.json](https://rankedbytask.com/facts.json)

| Field | Type | Meaning |
| --- | --- | --- |
| tool | string | Tool name. |
| slug | string | Tool identifier. |
| fact | string | Kind of fact, for example Monthly price, Free tier or Rank. |
| value | string | Value as published. This field is text, including values such as "$9.99" or "Check site". |
| as_of | date | Date associated with the fact. |
| source_url | string | Source of the fact. |
| page_url | string | Related page on Ranked By Task. |

## catalog.csv and catalog.json

Source: [open-data.json](https://rankedbytask.com/open-data.json)

| Field | Type | Meaning |
| --- | --- | --- |
| id | string | Catalog identifier. |
| title | string | Name of the feed. |
| category | string | Catalog category. |
| url | string | Public URL of the feed. Some feeds need parameters; see the [developer documentation](https://rankedbytask.com/developers). |
| description | string | Description of the feed. |
| page | string or null | Related website page. |

## metadata.json and raw files

| Field | Meaning |
| --- | --- |
| retrieved_at | Timestamp when the export was downloaded, with time-zone offset. |
| retrieved_date | Date of the download. |
| timezone | Time zone used for the retrieval timestamp: America/Swift_Current. |
| attribution | Requested credit. |
| license | License for the exported data. |
| sources | For each source: its URL, the source's own update date if provided, and the SHA-256 checksum of the saved raw JSON file. |
| datasets | Row count and field names for each exported dataset. |

The files in `data/raw` preserve the complete source responses, reformatted as indented JSON.

---

The Ranked By Task team
