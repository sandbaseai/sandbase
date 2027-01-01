# Homebrew API: 3 endpoints with pricing and code examples

Call 3 Homebrew endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`brew-sh/get-cask`](../models/brew-sh/get-cask.md) | Inspecting a specific Homebrew macOS cask application by token or formulae.brew.sh URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=brew-sh%2Fget-cask#inspect) |
| [`brew-sh/get-formula`](../models/brew-sh/get-formula.md) | Inspecting a specific Homebrew CLI formula by name or formulae.brew.sh URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=brew-sh%2Fget-formula#inspect) |
| [`brew-sh/list-top-installs`](../models/brew-sh/list-top-installs.md) | Discovering popular Homebrew packages or searching install analytics by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=brew-sh%2Flist-top-installs#inspect) |

## Quick start

[Preview `brew-sh/get-cask` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=brew-sh%2Fget-cask) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "brew-sh/get-cask", "token_param": "firefox"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
