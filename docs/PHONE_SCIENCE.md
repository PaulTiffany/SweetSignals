# Phone Science methodology

**v0.4**

## 1. Purpose

Conduct reproducible research from a browser, including a phone. Separate research judgment from computational execution. Keep the research record independent of any chat, AI assistant or particular hosting service.

Keep data at its source when practical. Move computation to the data and retain compact evidence.

## 2. Architecture

1. Researcher defines the question.
2. Versioned experiment plan specifies the test.
3. Remote runner retrieves verified inputs.
4. Analysis runs and checks its outputs.
5. Evidence and a run record are saved.
6. Researcher reviews the result and decides what follows.

Use one analysis entry point for local and hosted execution. AI is optional.

## 3. Research contract

Before execution, record:

- Question, purpose, owner and experiment ID.
- Result class: formal derivation, exploratory experiment, AI-generated candidate hypothesis, researcher-approved hypothesis, confirmatory experiment or adjudicated claim.
- Inputs, source identities, selection and exclusion rules, units and calibration.
- Analysis, configuration, dependencies and seeds where relevant.
- Measurements, controls, expected evidence and resource limits.

Justify the design for the intended claim. Consider alternative explanations, baselines, sample size, measurement reliability, bias and uncertainty. Use appropriate controls and statistical methods; no single procedure suits every discipline.

For confirmatory work, obtain explicit human approval of the hypothesis, motivation, measurements, falsifier, decision thresholds and design before the test. Record the approved version, time, prior access to relevant data/results and registration identifier if applicable. Reserve appropriate tests or observations for confirmation. Use independent timestamped registration when required or warranted.

AI proposals and thresholds remain exploratory until approved. A frozen commit alone is not preregistration. Never relabel an exploratory result as confirmatory after the fact. Record deviations.

## 4. Data and provenance

Choose the smallest reproducible input:

- **Small original or redistributable file:** store it with its source and license.
- **Git-hosted dataset:** pin a submodule to a commit.
- **External file:** record the URL, version and expected digest; verify after fetching.
- **Scientific archive:** fetch only the specified products or subsets on the remote runner.
- **Mutable service:** record the query, version, retrieval time, selected IDs and digests. Retain the selected input if needed and permitted.

Cite the original producer and version-specific DOI or archive ID where available. Preserve source metadata, units, calibration, access terms and attribution. Use upstream archives rather than duplicating them. Make original data and derived evidence findable and reusable, subject to access rights.

Check actual consumed files against expected identities before analysis, including on cache hits. For submodules, verify the checkout, paths and file digests; Git tree pins do not necessarily identify LFS objects or external downloads. A code hash is not a data hash. A digest computed after acquisition identifies bytes but does not authenticate their origin.

Do not silently substitute unavailable inputs. Separate discovery from exact replay. If expected bytes cannot be recovered, report the limitation. A changed input or reduction is a new test, not exact replay.

## 5. Execution

- Review and commit the plan, code and input manifest.
- Run against the intended revision, using manual or narrowly scoped automatic triggers.
- Verify input identity, schema, units and resource limits before analysis.
- Pin dependencies and actions where feasible; record effective versions.
- Use least privilege. Keep secrets out of code, logs and evidence; never give privileged credentials to untrusted code.
- Bound time, transfer, storage, cost and run count. Count retries and partial downloads.
- Validate outputs, emit a receipt and retain useful failure diagnostics.
- Review the evidence and record the scientific disposition.

Failed preflight is not a negative scientific result. A valid counter-result is not an execution failure.

Before retrying, record the failed stage, diagnostic, repair and what changes. Retry transient failures within budget. Version design changes; obtain renewed approval for changed confirmatory designs. Stop when further runs are unlikely to add useful evidence.

## 6. Evidence

Keep a compact, phone-readable bundle. Suggested files:

- `summary.md`: question, result and limits.
- `manifest.json`: run, code, inputs and environment.
- `results.csv` or `results.json`: values and units.
- `validation_summary.json`: checks and scope.
- `SHA256SUMS`: evidence file digests.
- Plots, notebooks or proof artifacts if useful.

Record the run ID/link, command, versions, expected and actual inputs, measurements, controls, missing evidence and validation results. Declare exact or tolerance-based replay; record unavailable inputs. Preserve contrary results and failed attempts.

State what each check establishes: execution, input identity, numerical/invariant validation or scientific controls. A no-exception check is not numerical validation. An unsigned receipt is not independent attestation. Hashes establish integrity, not scientific truth. A formal proof establishes its stated proposition under its assumptions, not its correspondence to a physical system.

Save evidence supporting durable claims before temporary artifacts expire. Use a versioned repository or appropriate archive with rights and citation information. Retain raw inputs only when needed and permitted.

## 7. Research judgment

The researcher approves hypotheses and confirmatory design, reviews evidence and decides which claims are warranted. AI may propose, implement, critique and explain. Disclose material AI involvement, tools or versions when known, and how work was checked. Agreement among models is not independent evidence.

Distinguish measurement uncertainty, computational error, variation across observations and competing explanations. Distinguish reproduction using the same data, replication using new data, and generalization beyond the studied setting.

Apply the field's ethics, safety, consent, privacy, licensing and reporting requirements. Obtain necessary permissions or qualified review before work involving people, animals, hazardous materials or sensitive data/environments. Phone Science grants no authorization.

Use the smallest useful test. Expand only for a documented question or failure. Invite independent review where appropriate.

## 8. Acceptance criteria

From a browser, a researcher can:

- Inspect the plan and intended inputs.
- Initiate bounded, versioned execution.
- Identify actual inputs or limits on verification.
- Inspect results, failures and provenance.
- Distinguish execution validity from scientific claims.
- Direct replay without conversational memory or a particular assistant.

For template acceptance, test a fresh project on a phone: setup, README editing, Galileo, evidence retention and a small original study. Record missing steps and assistance needed by an independent beginner. Approval of the method is separate from usability evidence.

## Standards

Use relevant disciplinary standards. General references:

- [National Academies: reproducibility and replicability](https://www.nationalacademies.org/read/25303/chapter/3)
- [TOP: transparency and openness](https://www.cos.io/initiatives/top-guidelines)
- [FAIR: data stewardship](https://doi.org/10.1038/sdata.2016.18)
- [ALLEA: research integrity](https://allea.org/portfolio-item/european-code-of-conduct-2023/)

These guide practice; they do not confer certification.
