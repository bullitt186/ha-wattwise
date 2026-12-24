# ADR-0002: Maintenance only, no new features

- **Status:** Accepted
- **Date:** 2026-12-24

## Context

The app does what it was made for: planning one home battery. For some time only dependency updates went in, and the open issues
are questions. `docs/SCOPE.md` left the direction open, which suggested that features were planned.

## Decision

We will keep the app running and compatible, and add no features.

## Consequences

Feature requests are declined with a link to this decision. Forks are welcome under the licence. A later change of direction needs
a new ADR.

## Alternatives considered

- A Home Assistant integration that installs without AppDaemon: would end the setup questions, but is a rewrite.
- Planning further devices such as a heat pump or a car: leaves the purpose of a battery planner.
