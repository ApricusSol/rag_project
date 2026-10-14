This document contains information from: https://mavlink.io/en/guide/mavlink_2.html
New Features of MAVLink 2:
24 bit message ID - Allows over 16 million Unique message definitions in a dialect (MAVLink 1 was limited to 256)
Packet Signing - Authenticate that messages were sent by trusted systems
Message Extensions - Add new fields to existing MAVLInk message definitions without breaking binary compatibility for receivers that have not updated.
Empty-byte payload truncation - Empty (Zero-filled) bytes at the end of the serialized payload must be removed before sending (all bytes were sent in MAVLink 1, regardlenano ss of content).
Compatibility Flag/Incompatibility Flags - Allow for backwards compatible evolution of the protocol by indicating frames that must be handled in a special/non-standard way, while packets with incompatibility flags must be dropped if the flag is not supported).
MAVLink 2 adds support for message signing, which allows a MAVLink system to verify that messages originate from a trusted source.
Frame Format – For a signed packet the 0x01 bit of the incompatibility flag field is set true and an additional 13 bytes of “signature” data appended to the packet.
Link IDs – The 8 bit link ID is provided to ensure that the signature system is robust for multi-link MAVLink systems. Each implementation should assign a link ID to each of the MAVLink communication channels it has enabled and should put this ID in the link ID field. The link ID is especially important where there may be a significant latency difference between different links (such as WiFi combined with a telemetry radio).
Signature – The 48 bit (6 byte) signature is the first 48 bits of a SHA-256 hash of the complete packet (without the signature, but including the timestamp) appended to the secret key. The secret key is 32 bytes of binary data stored on both ends of a MAVLink channel (i.e. an autopilot and a ground station or MAVLink API).
