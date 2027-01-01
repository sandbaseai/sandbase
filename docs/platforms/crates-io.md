# crates.io API: 10 endpoints with pricing and code examples

Call 10 crates.io endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`crates/get-crate`](../models/crates/get-crate.md) | Look a crate up by name or pasted crates.io URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fget-crate#inspect) |
| [`crates/get-downloads`](../models/crates/get-downloads.md) | Chart or compare recent download activity; `search_crates` and `get_crate` already carry all-time and 90-day totals. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fget-downloads#inspect) |
| [`crates/get-owners`](../models/crates/get-owners.md) | Find who can post a crate; the ids feed `search_crates.user_id` / `team_id` and the login feeds `get_user`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fget-owners#inspect) |
| [`crates/get-summary`](../models/crates/get-summary.md) | A snapshot of the registry: size, trending crates, popular keywords and categories. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fget-summary#inspect) |
| [`crates/get-user`](../models/crates/get-user.md) | Profile a crate owner; the id feeds `search_crates.user_id` to list their crates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fget-user#inspect) |
| [`crates/get-version`](../models/crates/get-version.md) | Inspect a specific version: what it depends on, who published it and when. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fget-version#inspect) |
| [`crates/list-categories`](../models/crates/list-categories.md) | Discover category slugs for `search_crates.category`, or compare category sizes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Flist-categories#inspect) |
| [`crates/list-reverse-dependencies`](../models/crates/list-reverse-dependencies.md) | See who uses a crate and how (optional, dev-only, pinned requirement). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Flist-reverse-dependencies#inspect) |
| [`crates/list-versions`](../models/crates/list-versions.md) | Enumerate a crate's version history or find the highest release of each track; `get_version` adds dependencies for one version. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Flist-versions#inspect) |
| [`crates/search-crates`](../models/crates/search-crates.md) | Find Rust crates by words, category, keyword or owner before looking one up with `get_crate`; or list the most downloaded crates in a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=crates%2Fsearch-crates#inspect) |

## Quick start

[Preview `crates/get-crate` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=crates%2Fget-crate) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crates/get-crate", "name": "syn"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
