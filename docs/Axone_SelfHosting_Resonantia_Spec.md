# axone.me Localhost DNS, Nested Layers, Self Hosting, Resonantia DAW

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

## DNS
Split horizon axone.me. Host view: axone.me and bleats.axone.me resolve to 127.0.0.1.
Guest and LAN view: 10.77.0.0/24 on br-axoneme. Public view: registrar zone with public records only.
CoreDNS runs in L1 Enclave pVM. Plain DNS on bridge and LAN, DoT on 853 as dns.axone.me, DoH local.
AOSP build pins Private DNS hostname and resolver address in netd config, so bootstrap does not depend on public lookup.

## Nested layers
On device nested AVD means AVF and crosvm ARM64 guests, not desktop emulator images.
L0 bare metal: Linux 7.4, AOSP 17, drivers, Resonantia realtime audio.
L1 Enclave pVM: Kon77, BTRUFS, Tor, $QIRA, CoreDNS.
L2 service guests: mail, web, git, NAS pool, Prometheus tower, media.
L3 test guests: visible AVD and app sandboxes.

## Self hosting from the device
On device: internal DNS, Bleats web, git, NAS pool, Tor onion, tower metrics, LAN media, snapshots, render queue.
Partial: public web by onion or tunnel, mail receive and store, House node sync.
Relay needed: direct SMTP sending, public authoritative DNS, high traffic clearnet.
Mail sending needs static IP, matching reverse DNS, SPF, DKIM, DMARC, and open port 25. A phone on mobile data does not hold those, so mail sends through a relay while the mailbox and archive stay on device.

## Resonantia DAW, Media Production Suite, NDK integrated
Placement: L0 host for realtime latency. Render queue in L2, paid and accounted in $QIRA.
Audio: Oboe over AAudio, 48000 Hz, exclusive low latency.
NDK modules: engine DSP NEON, autotune, Equilibrivm EQ, spatial and binaural, mastering, stem split and karaoke, ID3v4 tagger, Vulkan visualizer.
Master: 64-bit float mix bus, 48-bit master lane, 32-bit float fallback, 48 kHz QVBR 320 delivery.
Suite: timeline, MIDI, 808 sampler, vocal chain, House Mastering Layer, lyrics and sheet sidecars, album art, ringtone trimmer.
