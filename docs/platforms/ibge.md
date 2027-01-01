# IBGE API: 12 endpoints with pricing and code examples

Call 12 IBGE endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`servicodados-ibge-gov-br/agregado-dados`](../models/servicodados-ibge-gov-br/agregado-dados.md) | Official population or household count of a Brazilian municipality, state or the country (Census 2022: 4709/93 population, 4712/381… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fagregado-dados#inspect) |
| [`servicodados-ibge-gov-br/agregado-metadados`](../models/servicodados-ibge-gov-br/agregado-metadados.md) | Pick the variavel ids, classificacao/categoria ids, nivel and periods to pass to agregado_dados. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fagregado-metadados#inspect) |
| [`servicodados-ibge-gov-br/agregados`](../models/servicodados-ibge-gov-br/agregados.md) | Find the agregado id (and then, with agregado_metadados, the variable and classification ids) before calling agregado_dados. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fagregados#inspect) |
| [`servicodados-ibge-gov-br/calendario`](../models/servicodados-ibge-gov-br/calendario.md) | When the next IPCA / PNAD / PIB release is scheduled, or the release history of a product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fcalendario#inspect) |
| [`servicodados-ibge-gov-br/cnae`](../models/servicodados-ibge-gov-br/cnae.md) | Decode a CNAE code from a company registry (7-digit subclasse 0111301, 5-digit classe 01113) or browse the hierarchy. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fcnae#inspect) |
| [`servicodados-ibge-gov-br/localidade`](../models/servicodados-ibge-gov-br/localidade.md) | Get Brazilian locality names and administrative parent hierarchies, including states and regions, by administrative level and IBGE… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Flocalidade#inspect) |
| [`servicodados-ibge-gov-br/localidades`](../models/servicodados-ibge-gov-br/localidades.md) | Resolve IBGE codes before querying agregados (N3 = estado id, N6 = municipio id), enumerate the municipalities of a state, or find a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Flocalidades#inspect) |
| [`servicodados-ibge-gov-br/malha`](../models/servicodados-ibge-gov-br/malha.md) | Draw or geo-join a Brazilian state, municipality or region; get its centroid and area in km2. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fmalha#inspect) |
| [`servicodados-ibge-gov-br/nomes`](../models/servicodados-ibge-gov-br/nomes.md) | How common a Brazilian first name is, how its popularity changed by decade, or where in Brazil it concentrates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fnomes#inspect) |
| [`servicodados-ibge-gov-br/nomes-ranking`](../models/servicodados-ibge-gov-br/nomes-ranking.md) | Most common names in Brazil or a state, by decade or sex. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fnomes-ranking#inspect) |
| [`servicodados-ibge-gov-br/noticias`](../models/servicodados-ibge-gov-br/noticias.md) | Recent IBGE releases (IPCA, PNAD, PIB...), news about a product or matching a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fnoticias#inspect) |
| [`servicodados-ibge-gov-br/paises`](../models/servicodados-ibge-gov-br/paises.md) | A country fact sheet or a UN-sourced indicator series (GDP per capita, population, life expectancy...) as IBGE republishes them, for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=servicodados-ibge-gov-br%2Fpaises#inspect) |

## Quick start

[Preview `servicodados-ibge-gov-br/agregado-dados` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=servicodados-ibge-gov-br%2Fagregado-dados) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "servicodados-ibge-gov-br/agregado-dados", "agregado": 1737}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
