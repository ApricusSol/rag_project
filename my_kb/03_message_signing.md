Timestamp Handling – The timestamp is a 48 bit number with units of 10 microseconds since 1st January 2015 GMT. For systems where the time since 1/1/1970 is available (the unix epoch) you can use an offset in seconds of 1420070400.
All timestamps generated must be at least 1 more than the previous timestamp sent in the same session for the same link/(SystemID, ComponentID, LinkID) tuple. The timestamp may get ahead of GMT time if there is a burst of packets at a rate of more than 100 thousand packets per second.
A MAVLink-enabled device may not know the current GMT time, for example if it does not have a reliable time source, or if it has just booted and not yet obtained the time from GPS or some other system.
Accepting Signed Packets – When a signed packet arrives it should be discarded if the:
·      Timestamp is older than the previous packet from the same logical stream - where a logical stream is defined as the sequence of MAVLink packets with the same (SystemID, ComponentID, LinkID) tuple.
·      Computed 48 bit signature does not match the signature included in the packet.
·      The timestamp is more than 1 minute (6,000,000) behind the local system’s timestamp.
Accepting Unsigned Packets – MAVLink libraries should provide a mechanism that allows a system to conditionally accept unsigned packets.
The Rules for accepting these packets will be implementation specific, but could be based on a combination of a parameter setting, transport type, message type, (in)compatibility flags, etc.
Accepting Incorrectly Signed Packets – MAVLink libraries should provide a mechanism that allows a system to conditionally accept incorrectly signed packets
This feature might be useful for finding a lost vehicle with a corrupted security key (the GCS could choose to still display position information, albeit ideally with a different “untrusted” icon).
Secret Key Management – A Secret key Is 32 bytes of binary data that are used to create message signatures that can be verified by other holders of the key. The key should be created on one system in the network (often a GCS) and shared to other trusted devices via secure channels. Systems must have a shared key in order to be able to communicate. 
The secret key should be stored in persistent storage, and must not be exposed via any publicly accessible communication protocol. In particular, the key must not be exposed in MAVLink parameters, MAVLink log files or dataflash log files that may be used for public log analysis.
Logging – In order to avoid leaking the secret key used for signing, systems should omit SETUP_SIGNING messages from logs (or replace the secret with 32 0xFF bytes in the logged message).
Similarly, signed packets should have the signature incompatibility bit cleared and the signature block removed before being put into telemetry log files. This makes it harder for potential attacker to collect large amounts of signature data with which to attack the system.
