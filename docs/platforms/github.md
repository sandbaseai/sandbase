# GitHub API: 35 endpoints with pricing and code examples

Call 35 GitHub endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search GitHub in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22GitHub%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`github/advisory`](../models/github/advisory.md) | One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or malware), severity,… | variable (reference: $0.01) |
| [`github/commit-detail`](../models/github/commit-detail.md) | Get detailed metadata and file statistics for a specific GitHub commit using a commit URL or a repository identifier and SHA hash. | $0.001188 per run in this example (actual price may vary) |
| [`github/discussion-detail`](../models/github/discussion-detail.md) | Get detailed information, body text, and initial replies for a GitHub discussion using its URL or repository and discussion number. | $0.001 per run in this example (actual price may vary) |
| [`github/file`](../models/github/file.md) | The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com URL, a github.com blob… | variable (reference: $0.002) |
| [`github/issue-comments`](../models/github/issue-comments.md) | List the comments on a GitHub issue or pull request by its URL, oldest first, with each commenter's login, their relationship to the… | variable (reference: $0.0012) |
| [`github/issue-counts`](../models/github/issue-counts.md) | Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for the given state… | variable (reference: $0.01) |
| [`github/labels`](../models/github/labels.md) | The labels defined in a repository (name, color, description, whether GitHub-default), one page of up to 100. | variable (reference: $0.01) |
| [`github/latest-release`](../models/github/latest-release.md) | The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag, post date, author and… | variable (reference: $0.01) |
| [`github/malware-advisories`](../models/github/malware-advisories.md) | Malicious-package advisories from the GitHub Advisory Database (type malware), newest first by default: the package and ecosystem, the… | variable (reference: $0.01) |
| [`github/mcp-servers`](../models/github/mcp-servers.md) | List Model Context Protocol (MCP) servers cataloged in the GitHub registry using cursor-based page tokens. | $0.045 per run in this example (actual price may vary) |
| [`github/org-members`](../models/github/org-members.md) | List public members of a GitHub organization using an organization name or profile URL. | $0.016791 per run in this example (actual price may vary) |
| [`github/pull-detail`](../models/github/pull-detail.md) | Get detailed metadata for a GitHub pull request using its URL or repository path and number. | $0.001188 per run in this example (actual price may vary) |
| [`github/releases`](../models/github/releases.md) | One page of a repository's releases, newest first, including pre-releases and drafts visible to the public, each with tag, name, notes… | variable (reference: $0.01) |
| [`github/repo-advisories`](../models/github/repo-advisories.md) | Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of them by GHSA id or… | variable (reference: $0.01) |
| [`github/repository`](../models/github/repository.md) | Fetch a GitHub repository's metadata by URL (stars, forks, language, topics, license, and timestamps). | variable (reference: $0.0012) |
| [`github/repository-commits`](../models/github/repository-commits.md) | List commit history for a GitHub repository URL or owner/repo string, ordered newest first. | $0.036–$0.144 per run in these examples (actual price may fall outside this range) |
| [`github/repository-contributors`](../models/github/repository-contributors.md) | List the people who have committed to a GitHub repository by repository URL, ordered by number of commits, with each contributor's login,… | variable (reference: $0.0012) |
| [`github/repository-discussions`](../models/github/repository-discussions.md) | List discussions from a GitHub repository, with optional category filtering and pagination support. | $0.06 per run in this example (actual price may vary) |
| [`github/repository-forks`](../models/github/repository-forks.md) | List the forks of a GitHub repository by repository URL, with each fork's owner, description, stars, language and last push. Sort by… | variable (reference: $0.0012) |
| [`github/repository-issues`](../models/github/repository-issues.md) | List a GitHub repository's issues and pull requests by repository URL (GitHub lists pull requests as issues), with each one's author,… | variable (reference: $0.0012) |
| [`github/repository-readme`](../models/github/repository-readme.md) | Get a GitHub repository's README by repository URL, as the Markdown text the maintainers wrote, with its file name, path and size. Use it… | variable (reference: $0.0012) |
| [`github/search-advisories`](../models/github/search-advisories.md) | Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by ecosystem, severity, CVE, CWE… | variable (reference: $0.01) |
| [`github/search-issues`](../models/github/search-issues.md) | Search issues and pull requests across GitHub with GitHub's own search syntax (repo:, is:pr, is:issue, author:, label:, opened:...), with… | variable (reference: $0.0024) |
| [`github/search-repos`](../models/github/search-repos.md) | Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust, stars:>1000, topic:llm,… | variable (reference: $0.01) |
| [`github/search-users`](../models/github/search-users.md) | Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers: location, primary… | variable (reference: $0.01) |
| [`github/trending-developers`](../models/github/trending-developers.md) | List trending GitHub developers (rank, username, name, avatar, and their most popular repository), optionally filtered by programming… | variable (reference: $0.0012) |
| [`github/trending-repositories`](../models/github/trending-repositories.md) | List GitHub Trending repositories (rank, stars, stars gained today, language, and description), filterable by language and time window. | variable (reference: $0.0012) |
| [`github/user`](../models/github/user.md) | Fetch a GitHub user's public profile by handle (name, bio, company, location, followers, and repo counts). | variable (reference: $0.0012) |
| [`github/user-activity`](../models/github/user-activity.md) | List a GitHub user's public contribution activity by handle (grouped monthly summaries of commits, pull requests, and issues with… | variable (reference: $0.0012) |
| [`github/user-contributions`](../models/github/user-contributions.md) | Fetch a GitHub user's contribution graph for a year (total contributions plus per-day counts and heatmap intensity). | variable (reference: $0.0012) |
| [`github/user-followers`](../models/github/user-followers.md) | List a GitHub user's followers by handle (each follower's login, type, avatar, and profile URL) with pagination. | variable (reference: $0.0012) |
| [`github/user-following`](../models/github/user-following.md) | List the GitHub users a given user follows by handle (each account's login, type, avatar, and profile URL) with pagination. | variable (reference: $0.0012) |
| [`github/user-pull-requests`](../models/github/user-pull-requests.md) | List a GitHub user's public pull requests by handle (title, repository, state, creation date, and URL) with optional date filtering and… | variable (reference: $0.0012) |
| [`github/user-repositories`](../models/github/user-repositories.md) | List a GitHub user's public repositories (name, description, language, stars, and forks) with sorting and cursor pagination. | variable (reference: $0.0012) |
| [`github/workflow-runs`](../models/github/workflow-runs.md) | List GitHub Actions workflow runs for a repository, ordered with newest runs first. Requires a public repository URL or identifier. | $0.045 per run in this example (actual price may vary) |

## Quick start

[Preview `github/advisory` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=github%2Fadvisory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/advisory", "cve_id": "CVE-2026-130175"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
