# Roadrunner AVD Telemetry Amendment

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

Roadrunner AVD sits in L2 at 10.77.0.18, roadrunner.axone.me.
Role: Operator dial switchboard, virtual network controller, line switchboard NIC controller for the VPAN.
Lines patched: dns, mail, bleats web, git, qira, tor, nas pool, resonantia render, tower, vnc private.

Telemetry: yes. Roadrunner is the collector.
L0 host agent exports counters over vsock. Guest reads virtio and nftables line counters.
Sources: CPU, thermal, battery, UFS, BTRUFS pool, per line network, local DNS, Tor health, $QIRA metrics, Resonantia latency and xruns, guest health.
Store: Prometheus at tower.axone.me:9090, snapshots on BTRUFS @telemetry.
Rule: telemetry stays on device, signed, no third party export. Export only by explicit switch over Tor.
Limit: guest cannot see host hardware directly, so the host agent is the meter reader and Roadrunner is the switchboard that logs every line.
