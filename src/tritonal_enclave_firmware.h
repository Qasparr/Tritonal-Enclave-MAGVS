/* Tritonal Enclave firmware control layer. All Rights Reserved, without Prejudice. -ARR */
#ifndef TRITONAL_ENCLAVE_FIRMWARE_H
#define TRITONAL_ENCLAVE_FIRMWARE_H
#include <stdint.h>
#include <stddef.h>

#define ENCLAVE_REGISTER_ENTRIES   8192u
#define ENCLAVE_CUBE_CELLS         1331u   /* 11^3 */
#define ENCLAVE_CHANNELS           9u      /* axoneme outer doublets */
#define ENCLAVE_CENTRAL_PAIR       2u
#define ENCLAVE_CHANNEL_BITS       84u     /* 14 codons x 6 bit */
#define ENCLAVE_MANIFEST_BITS      756u    /* 9 x 84 */
#define ENCLAVE_MANIFEST_BYTES     96u     /* 12-bit header + 756 = 768 */
#define ENCLAVE_AUG_MAGIC6         0x23u   /* A=10 U=00 G=11 -> 100011, locked mapping */
#define ENCLAVE_WORD_BITS          64u

/* One register entry. 8192 entries x 8 bytes = 64 KiB table. */
typedef struct {
    uint16_t seed13;      /* 0..8191, anchor is bit 12 */
    uint16_t cell11;      /* 0..1330 cube cell */
    uint8_t  stratum2;    /* 0..3 */
    uint8_t  intensity8;
    uint16_t colovr16;    /* packed register colour */
} enclave_entry_t;

/* Channel fields before packing. Packed form is 84 bits:
   id4 state4 version16 seed13 cell11 stratum2 anchor1 intensity8 flags8 crc16 parity1 */
typedef struct {
    uint8_t  id;          /* 0..8 subsystem channel */
    uint8_t  state;
    uint16_t version;
    uint16_t seed13;
    uint16_t cell11;
    uint8_t  stratum2;
    uint8_t  anchor1;
    uint8_t  intensity8;
    uint8_t  flags8;
} enclave_channel_t;

typedef enum {
    ENCLAVE_GATE_MARS_ENTER = 0,    /* write / update path */
    ENCLAVE_GATE_PALLOR_REFLECT = 1 /* verify / rollback path */
} enclave_gate_t;

/* Implemented in the shared encoder. Deterministic, no allocation, no floating point. */
int enclave_pack_manifest(const enclave_channel_t ch[ENCLAVE_CHANNELS],
                          uint8_t anchor, uint8_t out[ENCLAVE_MANIFEST_BYTES]);
int enclave_unpack_manifest(const uint8_t in[ENCLAVE_MANIFEST_BYTES],
                            enclave_channel_t ch[ENCLAVE_CHANNELS], uint8_t *anchor);
uint64_t enclave_cube_address(uint16_t seed13); /* anchor, stratum, x, y, z packed */

#endif
