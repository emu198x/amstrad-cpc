# amstrad-cpc

An Amstrad CPC 464, 664 and 6128 emulator for macOS, Linux and Windows, and
the Rust crates it is built from: the three boards, the wiring they share, and
a headless runtime.

## Running the emulator

With [Homebrew](https://brew.sh/), on macOS or Linux:

```sh
brew install emu198x/tap/emu198x-amstrad-cpc
```

Or take an archive for macOS, Linux or Windows from the
[downloads page](https://emu198x.github.io/downloads/).

The Mac version is for Apple silicon, and is supported on macOS 15 and later.
The last version for Intel Macs is
[0.63.0](https://github.com/emu198x/amstrad-cpc/releases/tag/emu198x-amstrad-cpc-v0.63.0).

You supply the CPC's own ROMs. Put them in `~/.emu198x/roms/amstrad-cpc/` as
`cpc464.rom`, `cpc664.rom` or `cpc6128.rom`, each 32 KB of operating system
followed by BASIC. The 664 and 6128 also need AMSDOS, as `amsdos.rom`.
MAME's `cpc464`, `cpc664` and `cpc6128` sets work too, as zips or loose files
under any name: known ROMs are recognised by checksum. Then:

```sh
emu198x-amstrad-cpc --model amstrad-cpc6128 --disk game.dsk
```

Type `CAT` to list the disc and `RUN"name` to start a program. `--help` lists
the rest, including tapes, scripts and screenshots.

## The crates

| Crate | What it is | Registry |
|---|---|---|
| [`emu198x-common-amstrad-cpc`](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-common-amstrad-cpc) | The shared machine: Z80, Gate Array, CRTC, PSG, PPI, disc controller and CDT tape | [crates.io](https://crates.io/crates/emu198x-common-amstrad-cpc) |
| [`emu198x-machine-amstrad-cpc464`](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-machine-amstrad-cpc464) | The fixed CPC464 configuration | [crates.io](https://crates.io/crates/emu198x-machine-amstrad-cpc464) |
| [`emu198x-machine-amstrad-cpc664`](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-machine-amstrad-cpc664) | The fixed CPC664 configuration | [crates.io](https://crates.io/crates/emu198x-machine-amstrad-cpc664) |
| [`emu198x-machine-amstrad-cpc6128`](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-machine-amstrad-cpc6128) | The fixed CPC6128 configuration | [crates.io](https://crates.io/crates/emu198x-machine-amstrad-cpc6128) |
| [`emu198x-runtime-amstrad-cpc`](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-runtime-amstrad-cpc) | Family metadata, snapshots and the headless runtime wrapper | [crates.io](https://crates.io/crates/emu198x-runtime-amstrad-cpc) |

Part of [Emu198x](https://emu198x.github.io/), a family of cycle-accurate
retro-computing emulators. The emulator here and Emu198x's browser players use
these crates.

## What it models

The common crate holds the whole machine. The three machine crates each fix
one configuration over it, and the runtime crate wraps all three.

- **Models:** the CPC464 with 64 KB and a cassette deck, the CPC664 with 64
  KB and a 3" disc drive, and the CPC6128 with the drive, 128 KB and the
  eight RAM configurations of its PAL.
- **Chips:** a Z80, the Gate Array, a 6845 CRTC, an AY-3-8912 and an 8255
  PPI, wired from a 16 MHz crystal.
- **Wait states:** the Gate Array holds `/WAIT` low so that each Z80 machine
  cycle lands on the microsecond grid. The crate drives it as the pin, not as
  a table of instruction lengths.
- **Video:** drawn at the dot clock, with the beam locked to the CRTC's sync
  pulses. Programs that move R2 or R7, split the screen or change mode
  mid-frame get what the registers say.
- **Disc:** a µPD765A at `&FB7E` and `&FB7F` on the 664 and 6128, with AMSDOS
  fitted as upper ROM 7.
- **Tape:** CDT files, with the TZX pulse lengths rescaled from
  3.5 MHz to the CPC's 4 MHz.
- **Runtime:** keyboard input, snapshots and debug queries.

The crates ship no firmware. You supply it.

The CRTC is set to the HD6845S variant for every model, and the video is
PAL only. The source does not say whether the 664 and 6128 fitted the same
CRTC as the 464, and I have not checked. It does not distinguish Gate Array
revisions either.

## Using it

```rust
use emu198x_machine_amstrad_cpc464::AmstradCpc;

// 16 KB of operating system followed by 16 KB of BASIC.
let firmware = std::fs::read("cpc464.rom").expect("firmware image");
let mut cpc = AmstradCpc::new(&firmware).expect("a 32 KB image");

// Run one PAL frame. The return value is the T-states it took.
let tstates = cpc.run_frame();
```

The [API documentation](https://docs.rs/emu198x-machine-amstrad-cpc464) is on
docs.rs. The [common crate](https://docs.rs/emu198x-common-amstrad-cpc) holds
most of the interface, and the
[runtime crate](https://docs.rs/emu198x-runtime-amstrad-cpc) is the one the
shell drives.

## How it is checked

Each row is a group of tests in
[the common crate's `tests/`](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-common-amstrad-cpc/tests)
or
[the runtime crate's](https://github.com/emu198x/amstrad-cpc/tree/main/crates/emu198x-runtime-amstrad-cpc/tests).
The firmware is copyrighted and not in the repository. Rows marked "needs
firmware" are `#[ignore]`d and run only on a machine that has it, so they
do not run on the public CI.

| Area | Checked against |
|---|---|
| Whole-instruction timing on the microsecond grid (needs firmware) | The CPC464 firmware guide's statement that memory accesses fall on microsecond boundaries |
| Interrupt cost: `RST $38` at 16 T-states, interrupt call at 20 | Longshot's *Amstrad CPC CRTC Compendium* v1.10, section 27.4 (needs firmware) |
| 6128 RAM configurations | The Anatomy of the CPCs, vol. 1 (Bruckmann, Englisch, Gerits and Steigers; Data Becker, 1985), RAM bank switching, and Caprice32's `ga_init_banking` |
| Z80 clock rate | The machine's own constants. It asserts the unstretched 4 T-state `NOP`, so it does not check `/WAIT` |
| Firmware boot, typed keys, disc `CAT` and `RUN`, tape loading (needs firmware) | Behaviour of the real firmware: the tests pass if it reaches its palette, runs a typed `POKE`, reads a catalogue through AMSDOS, or loads a tape. No other source is named |
| SHAKER | It loads and runs. The tests do not read its results |
| I/O trace | Real `OUT (C),A` instructions. No source is named |
| Start-up, save and restore, saved-state compatibility | Project-written firmware and the repository's own earlier saved states. These show the machine starts and that saves still load, not that it is accurate |

No test here compares the crates with a recording from a real CPC.

## Known accuracy bugs

Every Emu198x chip shares one issue tracker, in the
[emulator's repository](https://github.com/emu198x/emu198x/issues?q=is%3Aissue%20is%3Aopen%20label%3Achip%3Aamstrad-cpc),
where this repository's issues carry the `chip:amstrad-cpc` label. This list
was last checked against it on 10 December 2026.

No accuracy bugs are open against these crates.

## Uncertainties

These are places where I don't know that the crates are right.

- **`/WAIT` and interrupt timing.** I have not qualified the wait grid or
  the interrupt acknowledge timing against a hardware-derived trace of mixed
  instructions. Longshot's SHAKER suite supplied the only oracle for `/WAIT`;
  none of MAME, Arnold or Caprice32 models it as a pin.
  ([emu198x#2532](https://github.com/emu198x/emu198x/issues/2532))
- **What SHAKER concludes.** The tests show it loads and runs. Reading its
  results needs a CPC screen decoder that does not exist yet.
- **The monitor's frame length.** A frame ends where the monitor retraces.
  The source models that on the datasheet of the TDA1170, which it calls a
  common TV vertical deflection chip. It does not say a CPC monitor was
  measured.

## Not modelled

- **The CPC Plus and GX4000.** The ASIC is absent: its 4096-colour palette,
  sprites, programmable raster interrupts, DMA sound, split screen, soft
  scroll and AMS40489 CRTC.
  ([emu198x#2532](https://github.com/emu198x/emu198x/issues/2532))

## Reporting a difference from real hardware

Open an issue on
[emu198x/emu198x](https://github.com/emu198x/emu198x/issues/new/choose),
whether you use these crates on their own or inside the emulator. This
repository takes pull requests but not issues, so that every report is in
one place and nobody has to know which chip is at fault before filing.

The most useful reports name the CPC model and Gate Array revision, include
the program or register sequence, and say what real hardware does and how
you know: a manual page, a recording, or a test from a suite such as SHAKER.

## Contributing

See the [contributing guide](https://github.com/emu198x/.github/blob/main/CONTRIBUTING.md).
A fix should cite the hardware source it follows and come with a test that
fails without it.

## Releases and licence

Each crate is versioned on its own and bumps only when it changes; see the
changelog in each crate's directory, such as
[the emulator's](https://github.com/emu198x/amstrad-cpc/blob/main/crates/emu198x-amstrad-cpc/CHANGELOG.md)
or the
[common crate's](https://github.com/emu198x/amstrad-cpc/blob/main/crates/emu198x-common-amstrad-cpc/CHANGELOG.md).
Releases go through release-plz: merging its release pull request tags the
crates and publishes them. The emulator's tag builds its downloads and its
Homebrew formula.

Licensed GPL-2.0-or-later.
