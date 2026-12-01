# Sitemap Diff

See exactly what changed between two sitemap snapshots.

<p align="center"><img src="assets/banner.svg" alt="Sitemap Diff animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Sitemap changes are easy to miss during a migration or release. Comparing snapshots gives maintainers a small audit trail without crawling a live site.

## Features

- Reads local XML sitemap urlset and sitemapindex files.
- Compares URL membership and lastmod values.
- Reports additions, removals and metadata changes.
- Emits JSON for release checks.

## Run

```bash
python3 main.py before.xml after.xml
python3 main.py old.xml new.xml --json
python3 -m unittest discover -s tests -v
```

## Limitations

Nested sitemap files are not fetched automatically. URL comparison is exact after whitespace trimming; redirects, canonicalization and URL normalization are not inferred.

## License

MIT. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
