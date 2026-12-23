# Kon77 Integration Amendment: BTRUFS, Tor, $QIRA

Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. -ARR

Stack: Linux 7.4, AOSP 17 QPR2, NDK r30 LTS, arm64-v8a API 37.

## Kon77
Kon 77 (KY) Enclave identity and seal layer. It carries BTRUFS, Tor, and $QIRA as signed House services.

## BTRUFS
Btrfs core on UFS plus House pool, snapshot, and measured manifest layer.
Placement: dedicated Enclave volume. Userdata stays F2FS with file based encryption.
Subvolumes: @enclave, @kon77, @qira-ledger, @resonantia, @pool, @snapshots.
Snapshot before every OTA, driver port, and ledger seal. Rollback is a subvolume switch.
Encryption: dm-crypt volume, key through keystore and TEE path.
Kernel: CONFIG_BTRFS_FS=y, CONFIG_BTRFS_FS_POSIX_ACL=y.

## Tor
Native arm64 tor daemon as Enclave service.
SOCKS5 on 127.0.0.1:9050, local DNSPort, onion service for node sync.
Transparent proxy scoped to Enclave UID namespace by nftables. Whole device only by explicit switch.
Kernel: CONFIG_NF_TABLES=y, CONFIG_NFT_TPROXY=y, CONFIG_TUN=y.

## $QIRA
Supply cap 49M. Daemon: qira-pool-daemon.
Metrics: qira_supply_total, qira_staked, qira_resonantia_fees, qira_twin_synergy_bandwidth.
Ledger: append only on BTRUFS @qira-ledger, snapshot sealed, Grandmaster keyring signed.
Sync: Tor onion service between Enclave nodes.
Scope: Enclave pool accounting and settlement first. External bridge only if added later, as separate signed layer.

## Services
btrufs-mount, tor-enclave, qira-pool-daemon, kon77-seal. Each with init rc and SELinux domain.
