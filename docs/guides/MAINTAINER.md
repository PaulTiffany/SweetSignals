# Maintainer guide — host the execution, not a new service

## Minimal architecture

Keep one CLI for local and hosted execution. Git holds the source, experiment contract, input manifest, tests and small durable receipts. The CI workflow wraps the CLI and publishes a compact bundle. Raw data remain upstream or in temporary storage unless retention is necessary and lawful. The host is replaceable.

## Data acquisition choices

- **Small fixture:** Git-tracked file; record identity, origin, license and digest.
- **Git dataset:** submodule; verify expected and checked-out commit and consumed file digests, including external objects.
- **External file:** URL, version and SHA-256 index; verify digest and record citation and rights.
- **Large archive:** bounded download; record product ID, release, query and digests.
- **Cache:** apply the same checks on cache hits and misses.

If no expected digest exists, discovery can establish one; label the first acquisition as such. An exact replay must enforce the expected digest or stop. If the original data are no longer retrievable, mark exact replay unavailable. Do not silently substitute a new observation or reduction.

## Runner contract

- Scope triggers to experiment code and contract paths; provide manual dispatch. Record the resolved commit.
- Use least privilege (normally `contents: read`), pinned actions and locked dependencies where possible. Record effective software versions and runner environment. Never expose secrets to untrusted code or logs.
- Bound time, downloaded bytes, storage and concurrency. Count actual transfers, including retries and incomplete downloads. Configure an explicit job/compute budget before expanding a sweep.
- Validate target identity, schema, units, calibration and input hashes before analysis. Check submodule revisions, file digests and cache contents; do not rely on a minimum file size or a hash of the analysis script. Bind actual consumed input identities and the code revision separately in the receipt. Validate the result schema and appropriate known-answer, invariant or scientific controls after analysis. Record what each check establishes; generic execution checks must not be called numerical validation. Treat scientific disagreement separately from execution failure.
- Always attempt to emit a diagnostic/receipt when a stage fails. Use allowlisted output paths, exclude secrets and raw data by default, and make missing mandatory output an execution failure.
- Put small durable evidence in the appropriate versioned research repository or archive, through review; artifacts and caches are temporary. Public receipts must not depend on private source access or leak private inputs. Include hashes of evidence files, not secrets or credentials.

## Workflow example

Adapt the [Galileo workflow](../../.github/workflows/first-experiment.yml). Keep one analysis entry point, pinned actions, read-only access, bounded execution, failure receipts and artifact upload. Configure submodule checkout only when needed. Do not add privileged publishing to untrusted workflows.

## Acceptance test for a new project

A researcher on a phone can identify the contract and intended inputs, dispatch or inspect a run, identify its exact commit, inspect measured values and validation results, distinguish a counter-result from a broken run, and request replay. A second reader can do the same without the original chat. Start with a cheap fixture-based execution; test failure and negative-science cases before expensive real-data runs.
