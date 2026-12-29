# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Unknown car names, transmissions, fuel types, and body conditions now produce a field-specific Persian message and skip prediction ([#4](https://github.com/Mahdiwav/car-price-prediction/issues/4)).

## [1.1.0] - 2026-12-05

### Added

- MAE, MSE, RMSE, and R² are printed after training.
- MIT License, with matching license wording in the README.

### Fixed

- `creat_ai` returns a consistent 3-tuple on failure: `False`, `None`, and `None`.

## [1.0.0] - 2026-08-14

### Added

- Initial release of the car price prediction project.

[Unreleased]: https://github.com/Mahdiwav/car-price-prediction/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/Mahdiwav/car-price-prediction/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/Mahdiwav/car-price-prediction/releases/tag/v1.0.0
