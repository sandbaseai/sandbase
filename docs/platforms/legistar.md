# Legistar API: 6 endpoints with pricing and code examples

Call 6 Legistar endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`legistar/bodies`](../models/legistar/bodies.md) | The bodies a city tracks in Legistar: council, committees, planning and zoning boards, commissions and departments, with type, active… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legistar%2Fbodies#inspect) |
| [`legistar/legislation-detail`](../models/legistar/legislation-detail.md) | One legislative file by its numeric Legistar MatterId (matter_id from legislation_search, or the ID= parameter of a LegislationDetail.aspx… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legistar%2Flegislation-detail#inspect) |
| [`legistar/legislation-search`](../models/legistar/legislation-search.md) | Search a city's legislative files (ordinances, resolutions, council bills, rezonings, appointments) in its Legistar system by title… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legistar%2Flegislation-search#inspect) |
| [`legistar/meeting-agenda`](../models/legistar/meeting-agenda.md) | Agenda items of one meeting by its numeric Legistar EventId (event_id from meetings, or the LEGID= parameter of a MeetingDetail.aspx URL):… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legistar%2Fmeeting-agenda#inspect) |
| [`legistar/meetings`](../models/legistar/meetings.md) | Council, committee, planning and land-use board and commission meetings for a city: by date window, body id or body name substring, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legistar%2Fmeetings#inspect) |
| [`legistar/officials`](../models/legistar/officials.md) | Who holds office in a city's bodies: council members, committee and commission members and department heads from Legistar office records,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legistar%2Fofficials#inspect) |

## Quick start

[Preview `legistar/bodies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=legistar%2Fbodies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "legistar/bodies", "client": "seattle"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
