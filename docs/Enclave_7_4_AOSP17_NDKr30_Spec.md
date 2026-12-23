# Enclave on Linux 7.4, AOSP 17 QPR2, NDK r30

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

## Pins
- Kernel: Linux 7.4 mainline. Replaces vendor 5.15 and the ACK 6.18 GKI line for this build.
- Platform: AOSP android17-qpr2-release, SDK 37.2, API 37. Platform and HAL code builds in tree with Soong.
- NDK: r30 LTS 30.0.16248370 for signed builds. r31 beta1 is the bleeding lane, promoted only at stable.
- ABI: arm64-v8a, API 37, 16 KB aligned native libraries.

## Boundary truth
NDK builds userspace native code. It does not build the kernel and it does not build platform HAL services.
Kernel builds with LLVM Clang and LLD. HAL services build in AOSP. Enclave engine source dual builds both ways.

## Driver rule
No vendor 5.15 module loads on 7.4. Vermagic, KMI symbols, and internal APIs all moved.
Every SoC driver is forward ported from vendor source or replaced by a mainline driver.
GPU kernel driver and userspace blob stay a matched pair from the same release.

## Tiers
Tier 0 boot critical: device tree, pinctrl, clock, power domain, SMMU, UFS, PMIC, thermal, cpufreq, display, touch, USB.
Tier 1 daily: GPU, audio, camera, modem link, WiFi, Bluetooth, GNSS, fingerprint, sensor hub.
Tier 2 accelerators: video codec, NPU, ISP extras.

## Enclave placement
Kernel: built in misc driver, manifest ioctl, 64-bit register, measured log.
HAL: AIDL service in vendor, SELinux policy, VINTF entry.
Engine: Scalar Vector Matrix in native code, NDK CMake for store and app, Android.bp for platform.

## NDK build lane
cmake -DCMAKE_TOOLCHAIN_FILE=$NDK/build/cmake/android.toolchain.cmake -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-37 -DANDROID_STL=c++_shared

## Lanes in synergy
Visible QEMU and AVD bring up first, protected VM guest second, bare metal a14x third.
Same pins in all three lanes. No lane hides what it is.
