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
  inventory, advisory module update hints, and opt-in content verification.
  Hints are not a complete change feed and do not authorize skipping the
  inventory. Content verification downloads eligible files to compare bytes.
- **Distribution.** Stable packages are available from [PyPI](https://pypi.org/project/moodlebridge/)
  and GitHub Releases. The first PyPI release (v1.5.0) passed artifact parity
  and installed-package acceptance.
- **Lesson access.** Discover lessons and inspect access status without
  starting attempts. General lesson-page retrieval is not supported.

## Qualified infrastructure and experiments

- **Packaging.** The separate [PyPI publishing workflow](docs/pypi-publishing.md)
  is qualified for verification-only runs and explicit Trusted Publisher uploads.
  Each new upload requires release-specific verification; publication is not
  automatic.
- **Teacher mode (research only).** The disposable [Moodle laboratory](docs/development.md#real-moodle-tests)
  exercises a scoped, aggregate-only roster contract through both CLI and
  REST on Moodle 4.5 and 5.3. It does not expose a production teacher
  client, submission records, grades or writes. A production service
  would require a separately approved institutional authorization and
  data-handling contract, and independent qualification.

## Remaining work

- **Reliable incremental synchronization.** The examined Moodle 4.5/5.3
  metadata and timestamp APIs do not establish a complete change contract.
  Defer delta-only inventory until a suitable contract accounts for deletions,
  renames, visibility, permission changes, timestamp collisions and plugin
  behavior. Continue using fresh inventory and optional content verification.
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
