//! The published dumps of the CPC firmware, by chip, size and SHA-1.
//!
//! The names and checksums are those of MAME's ROM sets `cpc464`, `cpc664` and
//! `cpc6128`. `emu198x-shell` finds a chip by them whatever its file is called,
//! on its own or in a set's zip.

use emu198x_shell::{DumpPart, KnownFirmware};

use crate::profiles::{AMSDOS_FIRMWARE_ID, Model};

const AMSDOS: DumpPart = DumpPart::whole(
    "cpcados.rom",
    0x4000,
    "39102c8e9cb55fcc0b9b62098780ed4a3cb6a4bb",
);

const CPC464: &[KnownFirmware] = &[KnownFirmware::new(
    Model::Cpc464.firmware_id(),
    &[DumpPart::whole(
        "cpc464.rom",
        0x8000,
        "56d39c463da60968d93e58b4ba0e675829412a20",
    )],
)];
const CPC664: &[KnownFirmware] = &[
    KnownFirmware::new(
        Model::Cpc664.firmware_id(),
        &[DumpPart::whole(
            "cpc664.rom",
            0x8000,
            "073a7665527b5bd8a148747a3947dbd3328682c8",
        )],
    ),
    KnownFirmware::new(AMSDOS_FIRMWARE_ID, &[AMSDOS]),
];
const CPC6128: &[KnownFirmware] = &[
    KnownFirmware::new(
        Model::Cpc6128.firmware_id(),
        &[DumpPart::whole(
            "cpc6128.rom",
            0x8000,
            "5977adbad3f7c1e0e082cd02fe76a700d9860c30",
        )],
    ),
    KnownFirmware::new(AMSDOS_FIRMWARE_ID, &[AMSDOS]),
];

pub(crate) const fn known_firmware(model: Model) -> &'static [KnownFirmware] {
    match model {
        Model::Cpc464 => CPC464,
        Model::Cpc664 => CPC664,
        Model::Cpc6128 => CPC6128,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn every_dump_is_for_an_image_its_model_takes() {
        for model in [Model::Cpc464, Model::Cpc664, Model::Cpc6128] {
            let sources = model.firmware_sources();
            for entry in known_firmware(model) {
                assert!(
                    sources.iter().any(|source| source.id == entry.id),
                    "{model:?}: {}",
                    entry.id
                );
                assert_eq!(
                    entry.image_size(),
                    if entry.id == AMSDOS_FIRMWARE_ID {
                        0x4000
                    } else {
                        0x8000
                    },
                    "{model:?}: {}",
                    entry.id
                );
                for part in entry.parts {
                    assert!(part.offset + part.length <= part.size, "{}", part.chip);
                    assert_eq!(part.sha1.len(), 40, "{}", part.chip);
                }
            }
        }
    }
}
