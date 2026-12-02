# amstrad-cpc

The Amstrad CPC family: shared CPC wiring with the CDT tape adapter, the 464, 664 and 6128 boards, and the headless runtime.

| Crate | Registry |
|---|---|
| [`emu198x-common-amstrad-cpc`](crates/emu198x-common-amstrad-cpc) | [crates.io](https://crates.io/crates/emu198x-common-amstrad-cpc) |
| [`emu198x-machine-amstrad-cpc464`](crates/emu198x-machine-amstrad-cpc464) | [crates.io](https://crates.io/crates/emu198x-machine-amstrad-cpc464) |
| [`emu198x-machine-amstrad-cpc664`](crates/emu198x-machine-amstrad-cpc664) | [crates.io](https://crates.io/crates/emu198x-machine-amstrad-cpc664) |
| [`emu198x-machine-amstrad-cpc6128`](crates/emu198x-machine-amstrad-cpc6128) | [crates.io](https://crates.io/crates/emu198x-machine-amstrad-cpc6128) |
| [`emu198x-runtime-amstrad-cpc`](crates/emu198x-runtime-amstrad-cpc) | [crates.io](https://crates.io/crates/emu198x-runtime-amstrad-cpc) |

Part of [Emu198x](https://github.com/emu198x/emu198x), a family of
cycle-accurate retro-computing emulators. Used by the Emu198x Amstrad CPC binary and the browser fleet.

Each crate is versioned on its own and bumps only when it changes. Releases go
through release-plz: merging its release pull request tags the crate and
publishes it.

Licensed GPL-2.0-or-later.
