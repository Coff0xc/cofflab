# Vero Security — Taking over LiteLLM (curated excerpt)

Source: https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent
Advisory: GHSA-6g5v-v6mm-qqfv (BerriAI/litellm, published 2026-12-18, CVSS 3.1 9.9, no CVE assigned)
Disclosure: reported 2026-10-07, vendor response 2026-11-02, fix and advisory 2026-12-18.

## Mechanism (excerpt summary)

- LiteLLM proxy body checks (banned parameters such as `api_base` and
  `user_config`) run in auth-time middleware. To decide parsing, LiteLLM
  lowercases the Content-Type header, so a mixed-case
  `Multipart/Form-data` value is treated as a form and handed to Starlette.
- Starlette compares the header case-sensitively, does not match, returns
  an empty body `{}` and does not consume the raw request body. The auth
  check therefore inspects an empty body and approves the request.
- The endpoint handler re-reads the untouched raw body, parses the intact
  attacker JSON, and honors the smuggled `api_base` / `user_config`.
- With `api_base` the proxy sends its provider API key to an attacker
  listener. With `user_config` credential references of the form
  `os.environ/SOME_VAR`, any environment variable (master key, database
  URL, cloud keys) can be resolved and exfiltrated, starting from any
  low-privilege virtual key.
- With the master key, admin features (logging callback, default-on
  guardrail rewriting tool calls) give visibility into all agent traffic
  and command execution on coding agents routed through the gateway.
  Demonstrated in the authors' own test environment (provider key leak,
  master key leak, Claude Code Calculator execution); no downloadable
  exploit code is published with the article.

## Affected / fixed

- Affected: litellm < 1.108.33; >= 1.109.0, < 1.112.9;
  >= 1.113.0, < 1.113.7; >= 1.114.0, < 1.114.1. No special configuration.
- Fixed: 1.108.33 / 1.112.9 / 1.113.7 / 1.114.1.
- Workaround: at the edge, drop form requests whose Content-Type is not
  exactly lowercase `multipart/form-data` or
  `application/x-www-form-urlencoded`; rotate master/provider keys if
  compromise is suspected.
- Detection: edge logs for non-lowercase form Content-Type; spend logs
  with unrecognized `api_base` values.
