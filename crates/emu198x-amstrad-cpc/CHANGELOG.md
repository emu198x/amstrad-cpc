# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.63.4](https://github.com/emu198x/amstrad-cpc/compare/emu198x-amstrad-cpc-v0.63.3...emu198x-amstrad-cpc-v0.63.4) - 2027-01-01

### Fixed

- accept a disc command after a seek the program never acknowledged

## [0.63.3](https://github.com/emu198x/amstrad-cpc/compare/emu198x-amstrad-cpc-v0.63.2...emu198x-amstrad-cpc-v0.63.3) - 2026-12-30

### Fixed

- play the AY sound chip at its measured volumes

### Performance

- run the Amstrad CPC with about 74% less processor time
- run the Amstrad CPC with 8% less processor time

## [0.63.2](https://github.com/emu198x/amstrad-cpc/compare/emu198x-amstrad-cpc-v0.63.1...emu198x-amstrad-cpc-v0.63.2) - 2026-12-29

### Added

- separate Emu198x from the machine's name in window titles

## [0.63.1](https://github.com/emu198x/amstrad-cpc/compare/emu198x-amstrad-cpc-v0.63.0...emu198x-amstrad-cpc-v0.63.1) - 2026-12-24

### Added

- [**breaking**] end support for Intel Macs

## [0.63.0](https://github.com/emu198x/amstrad-cpc/compare/emu198x-amstrad-cpc-v0.62.1...emu198x-amstrad-cpc-v0.63.0) - 2026-12-22

### Added

- [**breaking**] recognise ROMs by checksum and move to shell 0.45

## [0.62.1](https://github.com/emu198x/amstrad-cpc/compare/emu198x-amstrad-cpc-v0.62.0...emu198x-amstrad-cpc-v0.62.1) - 2026-12-18

### Added

- build and release the CPC emulator here

## [0.62.0](https://github.com/emu198x/amstrad-cpc/releases/tag/emu198x-amstrad-cpc-v0.62.0) - 2026-12-17

### Changed

- The CPC emulator now has its own releases, so a CPC fix no longer waits for a
  release of all of Emu198x. It runs the CPC464, CPC664 and CPC6128 as 0.61.1
  did, and `brew install emu198x/tap/emu198x-amstrad-cpc` still installs it.

Versions up to 0.61 were released with the rest of Emu198x. Their changes are in
[its changelog](https://github.com/emu198x/emu198x/blob/main/CHANGELOG.md).
