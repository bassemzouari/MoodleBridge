# Roadmap

MoodleBridge 1.x is a read-only tool for students. The current public
release and installation instructions are in the [README](README.md).
The following distinguishes released features, qualified experiments, and
work that still requires a stronger contract or authorization.

## Available now

- **Knowledge retrieval.** Bounded selected-source reading, explicit local
  indexing and offline search, metadata listing, confirmed snapshot removal,
  and optional live retrieval by exact selection. Historical snapshots do
  not establish current access; live retrieval rechecks access without
  returning cached text. See [CLI](docs/cli.md) and [MCP](docs/mcp.md).
- **Course synchronization.** Account-bound manifests, fresh course
  inventory, and advisory module update hints. Hints are not a complete
  change feed and do not authorize skipping the inventory.
- **Lesson access.** Discover lessons and inspect access status without
  starting attempts. General lesson-page retrieval is not supported.

## Qualified infrastructure and experiments

- **Packaging.** The separate [PyPI publishing workflow](docs/pypi-publishing.md)
  has passed verification-only qualification. GitHub Releases remains the
  distribution channel until account-side Trusted Publisher setup and a
  successful first publication are verified.
- **Teacher mode (research only).** The disposable [Moodle laboratory](docs/development.md#real-moodle-tests)
  exercises a scoped, aggregate-only roster contract through both CLI and
  REST on Moodle 4.5 and 5.3. It does not expose a production teacher
  client, submission records, grades or writes. A production service
  would require a separately approved institutional authorization and
  data-handling contract, and independent qualification.

## Remaining work

- **Reliable incremental synchronization.** Investigate a complete per-file
  change contract only if it can account for deletions, renames, visibility,
  permission changes, timestamp collisions and plugin behavior. Continue
  using fresh metadata until such a contract is demonstrated.
- **Lesson content.** Defer until a content-only endpoint can be qualified.
  The current page APIs include navigation or assessment structures and
  may invoke lesson callbacks. Do not fetch these merely to filter them
  locally.
- **Teacher capabilities.** Revisit only when there is a concrete,
  institution-approved use case and scoped service. Any grading-write
  executor requires a separate authorization, threat model, concurrency
  and ambiguous-outcome recovery contract. It will never be a flag on the
  read-only client.

## Not planned

- Submitting work, posting to forums or taking quizzes on a user's behalf
  through an AI assistant.
- Scraping Moodle's HTML pages or using browser session cookies.
