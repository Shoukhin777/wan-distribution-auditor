# WAN Distribution Auditor

Created and owned by Shoukhin.

Compare observed traffic distribution across WAN lanes against intended weighted shares using exact arithmetic.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "lanes": [
    {
      "id": "lane-a",
      "weight": 1,
      "bytes": 1100
    },
    {
      "id": "lane-b",
      "weight": 2,
      "bytes": 1900
    }
  ],
  "max_deviation_basis_points": 500
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the modeled gate passed, 1 means findings or insufficient evidence, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Lane IDs, positive intended weights, nonnegative observed payload bytes, and maximum absolute share deviation in basis points. |
| Output | Per-lane expected and observed share, signed deviation, total bytes and a distribution gate. |
| Limitations | Offline comparison; assumes observations cover the same interval and distinct traffic. A byte-share mismatch does not establish a routing failure; connection-count balancing can differ from byte balancing. No routing configuration or traffic generation. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Multiwan #LoadBalancing #NetworkMonitoring #Bandwidth #NetworkAudit #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
