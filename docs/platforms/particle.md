# Particle API: 101 endpoints with pricing and code examples

Call 101 Particle endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Particle in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Particle%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`particle/advertising-co-occurrence`](../models/particle/advertising-co-occurrence.md) | Use for who a sponsor shares ad breaks with: the advertisers that buy the same inventory. | variable (reference: $0.05) |
| [`particle/advertising-company`](../models/particle/advertising-company.md) | Use for the company record behind a sponsor, an entity or a companies/search hit. | variable (reference: $0.01) |
| [`particle/advertising-company-overview`](../models/particle/advertising-company-overview.md) | Use for a company's podcast advertising footprint in one call, across all its brands. | variable (reference: $0.05) |
| [`particle/advertising-company-placements`](../models/particle/advertising-company-placements.md) | Use for the feed of a company's actual ad reads, episode by episode, to read or audit them. | variable (reference: $0.05) |
| [`particle/advertising-company-prospects`](../models/particle/advertising-company-prospects.md) | Use as a buy-side prospect list: where an advertiser could go next, with the shows it already buys as the reason. | variable (reference: $0.05) |
| [`particle/advertising-company-shows`](../models/particle/advertising-company-shows.md) | Use for where a company advertises, ranked by volume, with the reads to sample. | variable (reference: $0.05) |
| [`particle/advertising-episode`](../models/particle/advertising-episode.md) | Use for exactly who advertised in one episode, with the offer and where in the episode the read sits. | variable (reference: $0.05) |
| [`particle/advertising-leaderboard`](../models/particle/advertising-leaderboard.md) | Use for the biggest podcast advertisers overall, in a period, or on one network. | variable (reference: $0.05) |
| [`particle/advertising-leaderboard-preview`](../models/particle/advertising-leaderboard-preview.md) | Use for a quick read of who is spending most on podcasts this week and who is climbing. | variable (reference: $0.05) |
| [`particle/advertising-publisher`](../models/particle/advertising-publisher.md) | Use for how a network is monetised and who buys across it. | variable (reference: $0.05) |
| [`particle/advertising-publisher-shows`](../models/particle/advertising-publisher-shows.md) | Use for which of a network's shows carry the advertising. | variable (reference: $0.05) |
| [`particle/advertising-publisher-sponsors`](../models/particle/advertising-publisher-sponsors.md) | Use for who buys a network, and which of them buy it as a bundle: sort by podcast_coverage with a minimum. | variable (reference: $0.05) |
| [`particle/advertising-publishers-leaderboard`](../models/particle/advertising-publishers-leaderboard.md) | Use for which networks carry the most advertising, or monetise their catalogue most densely. | variable (reference: $0.05) |
| [`particle/advertising-show`](../models/particle/advertising-show.md) | Use for who sponsors a show and how heavily it is monetised. | variable (reference: $0.05) |
| [`particle/advertising-show-prospects`](../models/particle/advertising-show-prospects.md) | Use as a prospecting list for a show selling its own inventory: who buys shows like mine and has not bought me. | variable (reference: $0.05) |
| [`particle/advertising-show-sponsors`](../models/particle/advertising-show-sponsors.md) | Use for every advertiser on one show with counts and recency, or one company's brands on it. | variable (reference: $0.05) |
| [`particle/advertising-sponsor`](../models/particle/advertising-sponsor.md) | Use to find who is buying advertising, or to go from a sponsor back to the company paying for it. | variable (reference: $0.05) |
| [`particle/advertising-sponsor-publishers`](../models/particle/advertising-sponsor-publishers.md) | Use to tell network buys from per-show buys: a sponsor at 60 to 100 percent coverage of several publishers is buying bundles. | variable (reference: $0.05) |
| [`particle/advertising-sponsor-segments`](../models/particle/advertising-sponsor-segments.md) | Use to read the actual ad reads for a sponsor, then podcasts/segment/transcript for the words of one. | variable (reference: $0.05) |
| [`particle/advertising-sponsor-shows`](../models/particle/advertising-sponsor-shows.md) | Use for where an advertiser buys: the canonical footprint of one sponsor, or of a whole company across its brands. | variable (reference: $0.05) |
| [`particle/advertising-sponsors`](../models/particle/advertising-sponsors.md) | Use to find a sponsor by name or by company and pick up its id. | variable (reference: $0.05) |
| [`particle/advertising-sponsors-trending`](../models/particle/advertising-sponsors-trending.md) | Use for which advertisers are ramping podcast spend right now, by airdate. | variable (reference: $0.05) |
| [`particle/advertising-timeseries`](../models/particle/advertising-timeseries.md) | Use for how an advertiser's podcast spend trends by week or month, optionally on one show or network, and its host-read mix. | variable (reference: $0.05) |
| [`particle/bias-publisher`](../models/particle/bias-publisher.md) | Use for a network's political profile as a whole: how political its catalogue is and which way it leans. | variable (reference: $0.05) |
| [`particle/bias-publisher-shows`](../models/particle/bias-publisher-shows.md) | Use to list a network's shows by political lean, or only the ones in a bucket. | variable (reference: $0.05) |
| [`particle/bias-publishers-by-bucket`](../models/particle/bias-publishers-by-bucket.md) | Use for which publishers carry the most shows of one lean: the flip of a publisher's own bias profile. | variable (reference: $0.05) |
| [`particle/bias-publishers-leaderboard`](../models/particle/bias-publishers-leaderboard.md) | Use for which networks lean furthest left or right, are most political, or most ideologically diverse. | variable (reference: $0.05) |
| [`particle/bias-show`](../models/particle/bias-show.md) | Use for where a show sits politically and why, with the evidence to quote. | variable (reference: $0.05) |
| [`particle/charts-chart`](../models/particle/charts-chart.md) | Use for what podcasts are talking about most this week in one domain: the most-mentioned shows, films, games, teams or players, or the… | variable (reference: $0.1) |
| [`particle/charts-list`](../models/particle/charts-list.md) | Use to see which charts exist (all, tv-series, movies, video-games, nfl, nba, guests and so on) and who leads each, before fetching one… | variable (reference: $0.1) |
| [`particle/companies-competitors`](../models/particle/companies-competitors.md) | Use for a company's competitive set with the reason each one is on it, before comparing their podcast presence or advertising. | variable (reference: $0.05) |
| [`particle/companies-external-links`](../models/particle/companies-external-links.md) | Use to get a company's handles, domain, CIK or ticker. | variable (reference: $0.03) |
| [`particle/companies-people`](../models/particle/companies-people.md) | Use to find executives and role holders at a company, or the marketing, brand and partnerships contacts a sponsorship conversation would… | variable (reference: $0.05) |
| [`particle/companies-products`](../models/particle/companies-products.md) | Use to see what a company sells, structured by segment and product line, for example to match an ad read's offer to a product. | variable (reference: $0.05) |
| [`particle/companies-search`](../models/particle/companies-search.md) | Use to resolve a company by name, ticker, domain, CIK or Wikidata QID to the slug every company capability takes. | variable (reference: $0.01) |
| [`particle/entities-list`](../models/particle/entities-list.md) | Use for the most-discussed entities overall, in one show, or of one kind, or to fetch several entities by slug at once. | variable (reference: $0.01) |
| [`particle/entities-lookup`](../models/particle/entities-lookup.md) | Use when you hold a LinkedIn slug, a handle, a domain, a ticker or a CIK and need the Particle person or company: the reverse of the… | variable (reference: $0.01) |
| [`particle/entities-mentions`](../models/particle/entities-mentions.md) | Use to resolve an entity slug to its record and its linked company or person. | variable (reference: $0.01) |
| [`particle/entities-search`](../models/particle/entities-search.md) | Use to turn what someone typed into a specific person, company or entity and its slug, before asking what was said about it with… | variable (reference: $0.01) |
| [`particle/entities-topic`](../models/particle/entities-topic.md) | Use to place a topic in the taxonomy and see its neighbours. | variable (reference: $0.01) |
| [`particle/entities-topics`](../models/particle/entities-topics.md) | Use to find the topic_id that podcasts/search, podcasts/list and the guest capabilities filter on. | variable (reference: $0.03) |
| [`particle/entities-types`](../models/particle/entities-types.md) | Use to see what the type filter on entities/list can take. | variable (reference: $0.03) |
| [`particle/people-external-links`](../models/particle/people-external-links.md) | Use to get a person's LinkedIn or social handles. | variable (reference: $0.03) |
| [`particle/people-guest`](../models/particle/people-guest.md) | Use when the question is about someone as a podcast guest: how often they appear, where, and since when. | variable (reference: $0.03) |
| [`particle/people-guest-appearances`](../models/particle/people-guest-appearances.md) | Use for where someone has appeared, episode by episode, to read what they said: take episode.id to podcasts/transcript with speaker set to… | variable (reference: $0.03) |
| [`particle/people-guest-pitch-list`](../models/particle/people-guest-pitch-list.md) | Use to build a pitch list for a guest: the shows most like the ones that already booked them, with the venues to cite. | variable (reference: $0.05) |
| [`particle/people-guest-shows`](../models/particle/people-guest-shows.md) | Use for the set of shows behind a guest rather than the episodes: which shows book them and how often. | variable (reference: $0.03) |
| [`particle/people-guests`](../models/particle/people-guests.md) | Use to find guests by name, by show, by topic or by how often they appear, and pick up the person slug. | variable (reference: $0.03) |
| [`particle/people-guests-trending`](../models/particle/people-guests-trending.md) | Use for who is doing the podcast circuit right now: a book launch, a product unveil, a news moment, or someone new. | variable (reference: $0.05) |
| [`particle/people-profile`](../models/particle/people-profile.md) | Use to go from a name on an episode to the person: who they are, where they work and worked, and their profile links. | variable (reference: $0.01) |
| [`particle/people-show-guests`](../models/particle/people-show-guests.md) | Use for who has been on a show and how often. | variable (reference: $0.03) |
| [`particle/people-show-recommended-guests`](../models/particle/people-show-recommended-guests.md) | Use as a booking pipeline for a show: guests its peers chose that it has not had yet. | variable (reference: $0.05) |
| [`particle/podcasts-clips`](../models/particle/podcasts-clips.md) | Use to browse quotable moments by show, speaker or kind. | variable (reference: $0.03) |
| [`particle/podcasts-episode`](../models/particle/podcasts-episode.md) | Use episode.id from a search match to get the full record and, when available, its web URL or direct audio stream. | variable (reference: $0.01) |
| [`particle/podcasts-episode-clips`](../models/particle/podcasts-episode-clips.md) | Use for the quotable moments of an episode as bounded, playable ranges with a kind and a speaker. | variable (reference: $0.01) |
| [`particle/podcasts-episode-entities`](../models/particle/podcasts-episode-entities.md) | Use for what an episode was about in named things: the companies, people and products it discussed, ranked by salience. | variable (reference: $0.03) |
| [`particle/podcasts-episode-related`](../models/particle/podcasts-episode-related.md) | Use for who else covered this: the same story or subject on other shows, optionally within a week of the episode. | variable (reference: $0.03) |
| [`particle/podcasts-episode-segments`](../models/particle/podcasts-episode-segments.md) | Use to see the structure of an episode and pick the section to read: which time ranges are ads to skip, where the interview starts, what… | variable (reference: $0.03) |
| [`particle/podcasts-episode-speakers`](../models/particle/podcasts-episode-speakers.md) | Use to find who was on an episode and in what role, with the person slug to follow into people/profile or people/guest. | variable (reference: $0.03) |
| [`particle/podcasts-episode-topics`](../models/particle/podcasts-episode-topics.md) | Use to classify an episode by subject area, or to pick up a topic_id for filtering shows and episodes. | variable (reference: $0.03) |
| [`particle/podcasts-episodes-feed`](../models/particle/podcasts-episodes-feed.md) | Use to poll for new episodes of a set of shows or topics as they are transcribed: a resumable, strictly ordered pull. | variable (reference: $0.01) |
| [`particle/podcasts-episodes-list`](../models/particle/podcasts-episodes-list.md) | Use for episode-level filtering without dialogue: every episode a person spoke on, every episode featuring a company, a show's episodes in… | variable (reference: $0.01) |
| [`particle/podcasts-episodes-lookup`](../models/particle/podcasts-episodes-lookup.md) | Use when you hold a Spotify or Apple Podcasts episode link, a platform episode id, or an RSS guid and need the Particle episode id to read… | variable (reference: $0.01) |
| [`particle/podcasts-episodes-search`](../models/particle/podcasts-episodes-search.md) | Use to find podcast episodes and conversations that discussed a topic, such as podcast conversations about AI agents, by searching what… | variable (reference: $0.03) |
| [`particle/podcasts-episodes-timeseries`](../models/particle/podcasts-episodes-timeseries.md) | Use for a trend rather than a list: how often a person appeared by month, how a show's output changed, how many episodes discussed a term… | variable (reference: $0.01) |
| [`particle/podcasts-list`](../models/particle/podcasts-list.md) | Use to browse shows by attribute rather than by name: a topic, a language, a brand-suitability tier, a length band, a cadence, an ad-free… | variable (reference: $0.01) |
| [`particle/podcasts-lookup`](../models/particle/podcasts-lookup.md) | Use when you already hold an Apple collection id, Spotify show id, YouTube channel id or RSS feed URL and need the Particle podcast… | variable (reference: $0.01) |
| [`particle/podcasts-mentions`](../models/particle/podcasts-mentions.md) | Use for every line of dialogue about one person or company across podcasts: the read-everything-about-X call. | variable (reference: $0.03) |
| [`particle/podcasts-mentions-timeseries`](../models/particle/podcasts-mentions-timeseries.md) | Use for how mentions of a person or company trend by day, week or month, optionally within one show or network. | variable (reference: $0.03) |
| [`particle/podcasts-publisher`](../models/particle/podcasts-publisher.md) | Use to go from a show's publisher reference to the network record. | variable (reference: $0.03) |
| [`particle/podcasts-publisher-shows`](../models/particle/podcasts-publisher-shows.md) | Use to walk a network's catalogue by audience. | variable (reference: $0.03) |
| [`particle/podcasts-publishers`](../models/particle/podcasts-publishers.md) | Use to find a network's slug by name before asking about its shows, advertising, bias or suitability. | variable (reference: $0.03) |
| [`particle/podcasts-search`](../models/particle/podcasts-search.md) | Use to turn a show name into its slug and record. | variable (reference: $0.01) |
| [`particle/podcasts-segments`](../models/particle/podcasts-segments.md) | Use to pull one kind of section across a show: every interview, every ad read, every topic discussion in a date range. | variable (reference: $0.01) |
| [`particle/podcasts-show`](../models/particle/podcasts-show.md) | Use when a search or an episode record gave you a podcast id and the full show record is needed, including the publisher to go up to and… | variable (reference: $0.01) |
| [`particle/podcasts-show-episodes`](../models/particle/podcasts-show-episodes.md) | Use to get from a show to its episodes and their ids: the latest episode, an episode by title, or the run of episodes in a date range. | variable (reference: $0.03) |
| [`particle/podcasts-show-external-links`](../models/particle/podcasts-show-external-links.md) | Use to get a show's Apple, Spotify or YouTube ids and links, its social handles, or its website. | variable (reference: $0.03) |
| [`particle/podcasts-show-format`](../models/particle/podcasts-show-format.md) | Use for the exact rates and distributions behind a show's format: how often it has guests, how long episodes run, how often it posts and… | variable (reference: $0.03) |
| [`particle/podcasts-show-mentions`](../models/particle/podcasts-show-mentions.md) | Use for how much one show talks about a person or company: an episode-level roll-up inside one podcast. | variable (reference: $0.03) |
| [`particle/podcasts-show-ratings`](../models/particle/podcasts-show-ratings.md) | Use to read what listeners wrote about a show. | variable (reference: $0.01) |
| [`particle/podcasts-show-ratings-summary`](../models/particle/podcasts-show-ratings-summary.md) | Use for a show's average rating and count per storefront, plus the combined figure and what recent reviews say in aggregate. | variable (reference: $0.03) |
| [`particle/podcasts-show-related`](../models/particle/podcasts-show-related.md) | Use for shows like this one: competitive sets, a listener's next show, or the peer set a sponsor or guest pitch cites. | variable (reference: $0.03) |
| [`particle/podcasts-topics`](../models/particle/podcasts-topics.md) | Use to see which subject areas have the most shows. | variable (reference: $0.03) |
| [`particle/podcasts-transcript`](../models/particle/podcasts-transcript.md) | Use to read a whole episode rather than the excerpt a search returned. | variable (reference: $0.03) |
| [`particle/podcasts-transcript-mentions`](../models/particle/podcasts-transcript-mentions.md) | Use to see exactly where and how a company, person or product was discussed within one episode, with the dialogue around each mention. | variable (reference: $0.03) |
| [`particle/podcasts-transcript-preview`](../models/particle/podcasts-transcript-preview.md) | Use to read what was being said at a timestamp, or the opening of an episode, at a fifth of the full transcript's price. | variable (reference: $0.03) |
| [`particle/rankings-categories`](../models/particle/rankings-categories.md) | Use to find the category_slug the chart capabilities take. | variable (reference: $0.03) |
| [`particle/rankings-charts`](../models/particle/rankings-charts.md) | Use for today's chart: the US Apple overall top podcasts with no arguments, or a country and category. | variable (reference: $0.05) |
| [`particle/rankings-countries`](../models/particle/rankings-countries.md) | Use to find the country codes the chart capabilities take. | variable (reference: $0.03) |
| [`particle/rankings-history`](../models/particle/rankings-history.md) | Use for how a chart looked on past days, or how one show moved within it. | variable (reference: $0.05) |
| [`particle/rankings-movers`](../models/particle/rankings-movers.md) | Use for what debuted, climbed, fell or dropped off a chart since yesterday or over a window. | variable (reference: $0.05) |
| [`particle/rankings-show`](../models/particle/rankings-show.md) | Use for where a show charts today, everywhere it charts. | variable (reference: $0.05) |
| [`particle/rankings-show-history`](../models/particle/rankings-show-history.md) | Use for a show's chart trajectory over time. | variable (reference: $0.05) |
| [`particle/rankings-show-summary`](../models/particle/rankings-show-summary.md) | Use for how big a show is on the charts in one call: its best rank and how widely it charts. | variable (reference: $0.05) |
| [`particle/rankings-sources`](../models/particle/rankings-sources.md) | Use to check which chart sources exist and how fresh the snapshot is. | variable (reference: $0.03) |
| [`particle/suitability-category-publishers`](../models/particle/suitability-category-publishers.md) | Use to pivot on one category for a regulated or family brand: which networks carry the most, or least, alcohol, weapons, adult or… | variable (reference: $0.05) |
| [`particle/suitability-guest`](../models/particle/suitability-guest.md) | Use for what kind of shows a guest tends to appear on, in brand-safety terms. | variable (reference: $0.05) |
| [`particle/suitability-publisher`](../models/particle/suitability-publisher.md) | Use for how brand-safe a network's catalogue is as a whole and where its exposure sits. | variable (reference: $0.05) |
| [`particle/suitability-publisher-shows`](../models/particle/suitability-publisher-shows.md) | Use to build an inclusion or exclusion list inside one network: its shows by tier, or the ones exposed in a category. | variable (reference: $0.05) |
| [`particle/suitability-publishers-leaderboard`](../models/particle/suitability-publishers-leaderboard.md) | Use for the safest or riskiest networks to buy, or the most broadly placeable. | variable (reference: $0.05) |
| [`particle/suitability-show`](../models/particle/suitability-show.md) | Use for whether a show is safe to advertise on and in which categories it is exposed, with the evidence. | variable (reference: $0.05) |

## Quick start

[Preview `particle/advertising-co-occurrence` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=particle%2Fadvertising-co-occurrence) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-co-occurrence", "company_id": "betterhelp.com", "limit": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
