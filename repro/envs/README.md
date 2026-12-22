# Repro environments

One directory per product environment (`env_ref` in catalog). Each holds a compose fixture, a health/verify script, and an evidence seal. Fixtures marked inconclusive were not run on the authoring host (no Docker daemon) and need a third-party isolated run to confirm.
