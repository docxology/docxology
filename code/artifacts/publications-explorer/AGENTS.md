# AGENTS.md — `code/artifacts/publications-explorer/`

A standalone interactive bibliography viewer (`publications-explorer.html`) that loads
the same canonical catalog as the live publications page (`/data/works.json` when served
from the site root).

- Check [the ownership map](../../../GENERATED.md) for a recorded builder before attempting a rebuild.
- Its data comes from `data/works.json`, which is itself regenerated from
  `pages/BIBLIOGRAPHY.md`; a stale viewer usually means the catalog moved, not that the
  viewer is broken.
Repository rules: [root guide](../../../AGENTS.md).

Test the loaded catalog and follow a result to its work page. For a missing publication, trace [bibliography](../../../pages/BIBLIOGRAPHY.md) to [export](../../../data/works.json) before changing the viewer.
