# Exynos 1330 Enclave Driver Matrix

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

- **Boot, Knox, TEE, modem firmware**: KEEP VENDOR. Official signed packages only. Enclave reads state.
- **Kernel core 5.15 GKI line**: UPDATE AUDIT. Security backports. Module ABI must match exact build.
- **SoC drivers: clock, UFS, display, audio**: KEEP + AUDIT. Vendor modules. Re-verify on every firmware base.
- **Mali-G68 GPU kernel + userspace**: UPDATE AS PAIR. Kernel driver and Vulkan/OpenGL blobs version-locked.
- **Audio HAL and policy**: ADAPTER UPDATE. Resonantia above HAL. 48 kHz path, effects, routing.
- **Display composer HAL**: ADAPTER UPDATE. Colovr above composer. Panel timing stays vendor.
- **Camera, sensors, radio, fingerprint HALs**: KEEP BLOBS. Compatibility shims only when framework API moves.
- **Enclave misc driver**: NEW, PATH B. Manifest ioctl, register, measured log. Custom kernel only.
- **Enclave AIDL HAL service**: NEW. Vendor service interface, SELinux policy, VINTF entry.
- **Bleats OS service and store**: NEW. Scalar Vector Matrix engine in userspace.

## Paths

A locked: userspace control layer, no new kernel driver.
B custom kernel: Enclave module in vendor_dlkm against exact ABI.
C vendor integration: full HAL and driver work with vendor source and signing.

## Re-audit triggers

Firmware base, kernel version, HAL version, blob hash, SELinux, audio policy, composer version. Any one moves, matrix is re-measured.
