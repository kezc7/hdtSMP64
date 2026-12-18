# FSMP Community Edition changes

## 0.1.0-beta.1 (proposed, unreleased)

- Based on Faster HDT-SMP with its existing mesh simulation, XML handling, loader, configuration menu and scripting interfaces.
- Integrates Robert / Flob26's Settle and FSMP world-collision changes. Includes the fork's load-result handling, deferred actor scan, collider validation and constraint lifetime changes.
- Integrates Zorkanne33 / YoucefNabil's clothing recovery. Separates motion classification for testing and updates inertia after carried rotations.
- Includes earlier callback and task-wait fixes in this fork.
- Identifies the edition independently in the menu, logs, installer and Windows metadata. Keeps native identifiers and configuration paths.
- Replaces inherited publication jobs with CI artifacts, matching source, dependency records and checksums. The four CPU options use a common base FSMP installation.

No physics tuning was made during release preparation. For the boundaries of the test evidence see [TESTING.md](TESTING.md).
