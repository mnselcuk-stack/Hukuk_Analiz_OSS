# Security and responsible use

This is a public release candidate, not a hardened security product. Do not upload confidential case files, personal identifiers, credentials or private configuration to issues, pull requests or CI.

- Use a dedicated test workspace with synthetic data. The storage module uses cooperative locks, path checks and snapshots. It does not establish an OS security boundary; path races, configuration changes, filesystem semantics and raw write access remain relevant.
- The CLI bridge can transmit task text to external providers; its environment filtering and tool flags are not a guarantee of isolation. Verify executable provenance, current CLI support, provider data-processing terms and permitted data before use. No live model calls are made by the synthetic tests.
- Legal-rule and calendar completeness, reviewer authenticity and source evidence must be verified externally. A format-valid result or matching hash is not a verified fact.
- Report potential vulnerabilities privately to the repository owner; do not disclose sensitive data in public issues. A dedicated security reporting channel has not yet been configured.

Full independent security, third-party provenance and licensing review remain pending. Public visibility is not a security certification or an open-source license.
