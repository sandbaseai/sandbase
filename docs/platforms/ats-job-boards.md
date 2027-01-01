# ATS Job Boards API: 17 endpoints with pricing and code examples

Call 17 ATS Job Boards endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search ATS Job Boards in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22ATS%20Job%20Boards%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ats-jobs/company-jobs`](../models/ats-jobs/company-jobs.md) | List open job postings from an employer's career site using their company name or board URL. Returns job listings with titles, locations,… | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompany-jobs#inspect) |
| [`ats-jobs/company-stats`](../models/ats-jobs/company-stats.md) | Get hiring statistics and aggregate recruitment metrics for a specific employer using their career board identifier or link. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompany-stats#inspect) |
| [`ats-jobs/compare-companies`](../models/ats-jobs/compare-companies.md) | Compare hiring activity across up to eight employers by viewing open role counts, remote work ratios, salary transparency rates, and top… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompare-companies#inspect) |
| [`ats-jobs/compensation`](../models/ats-jobs/compensation.md) | List an employer's active job postings that include salary ranges, ordered by highest compensation first. Takes a company board name,… | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompensation#inspect) |
| [`ats-jobs/departments`](../models/ats-jobs/departments.md) | List an employer's open job positions grouped and ranked by department using their career site identifier or URL. Returns department… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fdepartments#inspect) |
| [`ats-jobs/detect-ats`](../models/ats-jobs/detect-ats.md) | Look up which applicant tracking system an employer's career board runs on using a board name or URL. Returns matching board links,… | [$0.001667 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fdetect-ats#inspect) |
| [`ats-jobs/employers`](../models/ats-jobs/employers.md) | List well-known employers alongside their career board URLs, applicant tracking systems, industry categories, and headquarters countries.… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Femployers#inspect) |
| [`ats-jobs/greenhouse-departments`](../models/ats-jobs/greenhouse-departments.md) | List the department hierarchy and open job counts for an employer on Greenhouse using company identifiers or job board URLs. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fgreenhouse-departments#inspect) |
| [`ats-jobs/greenhouse-offices`](../models/ats-jobs/greenhouse-offices.md) | List office locations and active hiring departments for an employer using Greenhouse, ordered by open job count. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fgreenhouse-offices#inspect) |
| [`ats-jobs/hiring-leaderboard`](../models/ats-jobs/hiring-leaderboard.md) | List leading employers within an industry sector ranked by active listings, remote work percentages, or recent posting activity. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fhiring-leaderboard#inspect) |
| [`ats-jobs/job-detail`](../models/ats-jobs/job-detail.md) | Retrieve full details for a single job listing across Greenhouse, Lever, Ashby, or Workable using a job link or identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fjob-detail#inspect) |
| [`ats-jobs/keyword-counts`](../models/ats-jobs/keyword-counts.md) | Count open job listings across career boards matching specific keywords, sorted by highest frequency. Takes up to 15 keywords and optional… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fkeyword-counts#inspect) |
| [`ats-jobs/locations`](../models/ats-jobs/locations.md) | List an employer's open job counts grouped by location in descending order using their career board identifier or link. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Flocations#inspect) |
| [`ats-jobs/recent-jobs`](../models/ats-jobs/recent-jobs.md) | List recently added or modified job listings across public career boards for specified companies or industry categories. Accepts company… | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Frecent-jobs#inspect) |
| [`ats-jobs/remote-jobs`](../models/ats-jobs/remote-jobs.md) | List remote and hybrid job openings across employer career boards by industry category or specific company names. | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fremote-jobs#inspect) |
| [`ats-jobs/salary-benchmarks`](../models/ats-jobs/salary-benchmarks.md) | List annual compensation metrics grouped by department or company from active career site listings. Filter by industry category, specific… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fsalary-benchmarks#inspect) |
| [`ats-jobs/search`](../models/ats-jobs/search.md) | Search open job listings across multiple company career sites by keyword, category, or specific employer boards. Returns matching roles… | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fsearch#inspect) |

## Quick start

[Preview `ats-jobs/company-jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ats-jobs%2Fcompany-jobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/company-jobs", "company": "stripe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
