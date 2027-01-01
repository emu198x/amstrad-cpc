# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.50.2](https://github.com/emu198x/amstrad-cpc/compare/emu198x-runtime-amstrad-cpc-v0.50.1...emu198x-runtime-amstrad-cpc-v0.50.2) - 2027-01-01

### Dependencies

- updated the following local packages: emu198x-common-amstrad-cpc, emu198x-machine-amstrad-cpc464, emu198x-machine-amstrad-cpc6128, emu198x-machine-amstrad-cpc664

## [0.50.1](https://github.com/emu198x/amstrad-cpc/compare/emu198x-runtime-amstrad-cpc-v0.50.0...emu198x-runtime-amstrad-cpc-v0.50.1) - 2026-12-30

### Performance

- run the Amstrad CPC with 8% less processor time

## [0.50.0](https://github.com/emu198x/amstrad-cpc/compare/emu198x-runtime-amstrad-cpc-v0.49.0...emu198x-runtime-amstrad-cpc-v0.50.0) - 2026-12-24

### Added

- [**breaking**] end support for Intel Macs

## [0.49.0](https://github.com/emu198x/amstrad-cpc/compare/emu198x-runtime-amstrad-cpc-v0.48.10...emu198x-runtime-amstrad-cpc-v0.49.0) - 2026-12-22

### Added

- [**breaking**] recognise ROMs by checksum and move to shell 0.45

## [0.48.10](https://github.com/emu198x/amstrad-cpc/compare/emu198x-runtime-amstrad-cpc-v0.48.9...emu198x-runtime-amstrad-cpc-v0.48.10) - 2026-12-18

### Added

- build and release the CPC emulator here

## [0.48.9](https://github.com/emu198x/amstrad-cpc/compare/emu198x-runtime-amstrad-cpc-v0.48.8...emu198x-runtime-amstrad-cpc-v0.48.9) - 2026-12-11

### Added

- expose opt-in CPU bus observations

### Fixed

- keep the CPC machine types unwind-safe

### Changed

- First release under the `emu198x-runtime-amstrad-cpc` name. Until now the crate was
  `runtime-amstrad-cpc`, versioned with the Emu198x suite and unpublished.
