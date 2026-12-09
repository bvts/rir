# Security reporting

The CLI comparison helper executes the commands in its configuration. Use only trusted commands in an isolated environment with sanitized fixtures. It is not a sandbox, and its output capture limit does not constrain disk use or descendant processes.

Never include tokens, credentials, personal information, or proprietary source in a public issue or evidence attachment. For a vulnerability, use [GitHub private vulnerability reporting](https://github.com/bvts/rir/security/advisories/new) if available. If private reporting is unavailable, open a public issue requesting a private contact without publishing exploit details or sensitive data.

Include the affected revision, Python/platform versions, a minimal sanitized reproduction, expected behavior, and observed impact. No response-time or support guarantee is currently published.
