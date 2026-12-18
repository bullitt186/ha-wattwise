# Changelog

All notable changes are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [SemVer](https://semver.org/).

## [Unreleased]

### Changed

- Contributing: one setup for people and coding agents from
  [repo-kit](https://github.com/bullitt186/repo-kit). `CONTRIBUTING.md` has the Definition of Done
  every pull request is reviewed against, `docs/SCOPE.md` says what belongs in the project, and
  feature work starts from an issue the maintainer has labelled `accepted`. New checks on pull
  requests: `PR hygiene`, a secret scan and dependency review. Nothing changes for users of the app.
- Contributing: an offline test suite (pytest, `tests/`) covers the consumption, Solcast and EPEX
  Spot forecasts and the constraints of the battery optimisation. CI runs it and the linters in
  pinned versions (`requirements-dev.txt`, `scripts/check.sh`); the Ruff settings in
  `pyproject.toml` now take effect. Only docstrings changed in `wattwise.py`; nothing changes for
  users of the app.
- Contributing: CI type-checks `wattwise.py` with mypy (strict, except for the methods that are
  not annotated yet), and a weekly mutation run (mutmut) reports how well the tests catch changes;
  `scripts/mutate.sh` runs it locally. Only type annotations and one local variable name changed in
  `wattwise.py`; nothing changes for users of the app.

### Fixed

- `battery_charging_switch` and `battery_discharging_switch` in `apps.yaml` now take effect; before,
  the app always used the default helpers. Setups that keep the defaults see no change
  ([#46](https://github.com/bullitt186/ha-wattwise/issues/46)).
- README: the example entity IDs for the three Solcast forecast sensors now show the defaults the app
  really uses (`..._prognose_heute`, `..._prognose_morgen`, `..._prognose_tag_3`); the price sensor default is
  listed, and `battery_buffer_sensor` is described as the buffer sensor, not the capacity sensor. Docs only.
- `price_forecast_sensor` in `apps.yaml` now takes effect; before, the app always read
  `sensor.wattwise_energy_prices`. Setups that keep the default see no change
  ([#37](https://github.com/bullitt186/ha-wattwise/issues/37)).
- Without `solar_forecast_sensor_day_after_tomorrow` in `apps.yaml`, the app used tomorrow's
  Solcast forecast for day 3. It now defaults to `sensor.solcast_pv_forecast_prognose_tag_3`
  (Solcast "Forecast Day 3"). The README spells the key as the app reads it
  (`solar_forecast_sensor_day_after_tomorrow`, not `...day-after-tomorrow`)
  ([#37](https://github.com/bullitt186/ha-wattwise/issues/37)).

### Security

- The nightly secret scan ignores one finding in the Git history: a value in `README.md`
  from 2024 that no longer exists on `main`. Nothing changes for users of the app.
