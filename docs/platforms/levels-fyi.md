# Levels.fyi API: 8 endpoints with pricing and code examples

Call 8 Levels.fyi endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`levels-fyi/company-benefits`](../models/levels-fyi/company-benefits.md) | Retrieve benefits and perks data for a specific company including benefit categories, descriptions, field values, and computed monetary… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fcompany-benefits#inspect) |
| [`levels-fyi/company-overview`](../models/levels-fyi/company-overview.md) | Retrieve a company profile overview including full company details (name, description, industry, ticker, HQ location, vesting info), a… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fcompany-overview#inspect) |
| [`levels-fyi/h1b-salaries`](../models/levels-fyi/h1b-salaries.md) | Retrieve paginated H-1B visa salary records for a given year, sorted by date descending. Each record includes company, job title, wage,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fh1b-salaries#inspect) |
| [`levels-fyi/internship-salaries`](../models/levels-fyi/internship-salaries.md) | Retrieve internship salary data across all companies. Returns the full dataset including monthly and hourly pay, location, season, year,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Finternship-salaries#inspect) |
| [`levels-fyi/job-families`](../models/levels-fyi/job-families.md) | Retrieve the full directory of job titles and families organized as a flat list. Each job family includes slug, name, category, focus… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fjob-families#inspect) |
| [`levels-fyi/jobs`](../models/levels-fyi/jobs.md) | Search Levels.fyi job listings by title or keyword and get each job with its salary range and estimated total compensation where… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fjobs#inspect) |
| [`levels-fyi/popular-companies`](../models/levels-fyi/popular-companies.md) | Retrieve a list of popular companies from the Levels.fyi directory with their slugs and salary page URLs. Returns approximately 24 top… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fpopular-companies#inspect) |
| [`levels-fyi/salary-summary-md`](../models/levels-fyi/salary-summary-md.md) | Retrieve an aggregate salary summary in Markdown format for a given company and optional job family. Includes median compensation, level… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=levels-fyi%2Fsalary-summary-md#inspect) |

## Quick start

[Preview `levels-fyi/company-benefits` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=levels-fyi%2Fcompany-benefits) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "levels-fyi/company-benefits", "company_slug": "stripe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
