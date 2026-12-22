//! Amstrad CPC family metadata and runtime surface.

mod debug;
mod input;
mod known_firmware;
mod profiles;
mod queries;
mod runtime;
mod snapshot;

pub use input::key_for_name;
pub use profiles::{AMSDOS_FIRMWARE_ID, Model, ROM_FIRMWARE_ID, profile_for, profiles};
pub use queries::AmstradCpcSessionQueryProvider;
pub use runtime::AmstradCpcRuntime;

#[cfg(test)]
mod board_baseline_tests;

mod machine;
pub use machine::AmstradCpc;

#[cfg(test)]
mod auto_trait_tests {
    fn assert_auto_traits<T: std::panic::UnwindSafe + std::panic::RefUnwindSafe + Send + Sync>() {}

    /// The CPU bus observer must not cost the public types their auto traits;
    /// losing them is a semver break for every downstream crate.
    #[test]
    fn public_types_keep_their_auto_traits() {
        assert_auto_traits::<crate::AmstradCpc>();
        assert_auto_traits::<crate::AmstradCpcRuntime>();
    }
}
