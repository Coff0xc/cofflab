# HaloPSA Halo2Shell — advisory snapshot (summary)

Collected 2026-12-28 UTC. Summary of public sources; no PoC code included.

- 2026-12-27: independent researcher publicly disclosed the "Halo2Shell"
  unauthenticated exploit chain for HaloPSA and published working PoC code
  on GitHub; tested against HaloPSA 2.250.112; researcher-rated 9.8; no CVE
  assigned yet. (Huntress)
- Chain (high level): anonymous POST /api/tickets with Slack-import flags
  bypasses authentication, attacker-controlled SQL lookup, admin API key
  minted, files staged via email storage, code execution via
  POST /api/EmailTemplate/preview (wkhtmltoimage), escalation to
  NT AUTHORITY\SYSTEM via SeImpersonatePrivilege.
- 2026-12-27 21:39 UTC: Halo confirmed a zero-day in /api/tickets, applied
  WAF rules, advised on-premises customers to block POST /api/tickets and
  POST /api/kbarticle/vote or take instances offline.
- 2026-12-27 22:37 UTC: all hosted instances taken offline as a precaution.
- 2026-12-28 00:03 UTC: Halo said the original vulnerability was patched
  with a validated fix; hosted instances kept offline.
- 2026-12-28 00:43 UTC: Halo confirmed some additional researcher-published
  vulnerabilities are valid and remain under patching.
- Huntress had not observed exploitation in the wild as of publication.
- No fixed version number or full affected range published as of collection.

Sources:
- https://www.huntress.com/blog/halo2shell-halopsa
- https://pwn.watch/i/halopsa-halo2shell-unauth-rce-zero-day-dec-2026
