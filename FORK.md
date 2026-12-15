# frappe-insights (Zephyrex fork)

A soft fork of [frappe/insights](https://github.com/frappe/insights). It tracks upstream release `v3.49.0` (branch
`version-3`) for Frappe v16. The fork merges new upstream releases. Upstream files keep upstream's formatting.

## Improvements on our main branch

- **Site database over TLS the way Frappe connects:** syncing the site's own database no longer fails against a
  MariaDB server with a self-signed certificate.
- **Migrate guard:** the `name_workbooks_as_strings` patch is skipped when the Insights Workbook table exists
  without its DocType record, instead of failing the site's migrate.
- **Pinned runtime dependencies:** pandas, SQLAlchemy, duckdb, sqlglot, ibis and the PostgreSQL drivers are pinned
  to exact versions, so CI tests what a site runs.
- **CI gate:** every push is tested on a fresh bench (install, migrate, tests and type and lint ratchets). The
  ratchets are measured only on the fork's own lines.
