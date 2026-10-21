MAVLink Security Hardening for Production Deployments
MAVLink is an open communication protocol designed for lightweight, low-latency communication between drones and ground stations. By default, all MAVLink messages are unauthenticated and unencrypted. This is intentional for development and testing, but production deployments must secure the link to prevent unauthorized access.
There are two ways to do that
Secure the link below MAVLink, using a radio configured with link-layer security, a VPN, etc. Configured with authenticated encryption, this uses standard, reviewed cryptography and gives confidentiality and authentication for all traffic on the link, not only MAVLink.
Hardening Checklist
1. Secure the Link
If the link is carried over an encrypted radio, a VPN or IPsec, that covers authentication and confidentiality for everything on it.
Steps:
1.        Connect to the vehicle over a trusted link (USB or other secure connection).
2.        Provision a 32-byte secret key using the SETUP_SIGNING message. This works on any link, but use a trusted one for initial provisioning.
3.        Provision the same key on all ground control stations and companion computers that need to communicate with the vehicle.
4.        Verify that unsigned messages from unknown sources are rejected.
2. Secure Physical Access
·      SD card: The signing key is stored at /mavlink/mavlink-signing-key.bin. Anyone with physical access to the SD card can read, modify, or remove the key file.
·      USB ports: USB follows the same signing rules as all other links. When signing is active, USB requires signed messages.
·      Debug ports (SWD/JTAG): If exposed, Debug Ports allow full firmware reflash and bypass all software security.
3. Secure Network Links
·      Prefer an encrypted transport where one is available: an encrypted radio link, a VPN, etc.
·      Do not expose MAVLink UDP/TCP ports to untrusted networks or the internet.
·      Place MAVLink communication links behind firewalls or VPNs.
·      Segment MAVLink networks from business or public networks.
·      When using companion computers, audit which network interfaces MAVLink is bound to.
4. Understand the Limitations
·      No encryption: Message signing provides authentication and integrity, but messages are sent in plaintext.
·      Unaudited implementation: The signing protocol was audited when it was drafted, but PX4's implementation of it has not been.
·      Allowlisted messages: A small set of safety-critical messages are always accepted unsigned on all links.
·      Key management: There is no automatic key rotation. Keys must be reprovisioned manually via a signed message.
·      Lost key recovery: If the signing key is lost on all GCS devices, the only recovery is physical: remove the SD card and delete the key file, or reflash via SWD/JTAG. There is no software-only recovery path.
Integrator Responsibility
PX4 is open-source flight controller firmware used by manufacturers and system integrators to build commercial and custom drone platforms.
Securing the communication links for a specific deployment is the responsibility of the system integrator. This includes:
·      Choosing appropriate radio hardware and link security
·      Enabling and managing MAVLink message signing
·      Restricting network access to MAVLink interfaces
·      Applying firmware updates that address security issues
·      Evaluating whether the default configuration meets the security requirements of the target application
