# BLINDWIRE
### Privacy-Oriented CLI Communication over Tor v3 Onion Services & OpenSSL TLS

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Tor-v3%20Onion%20Services-7D4698?style=for-the-badge&logo=torproject&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenSSL-TLS-721412?style=for-the-badge&logo=openssl&logoColor=white" />
  <img src="https://img.shields.io/badge/Cryptography-RSA--4096%20%7C%20SHA--256-0A9396?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platform-Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" />
</p>

<p align="center">
  <b>Privacy-Oriented Networking. Encrypted Transport. Cryptographic Identity Verification.</b>
</p>

---

## Overview

**BLINDWIRE** is a Python-based command-line communication project that explores privacy-oriented networking and cryptographic authentication through the integration of Tor v3 Onion Services and OpenSSL TLS.

The project establishes communication between a remote client and a locally hosted TLS server without requiring a conventional publicly exposed server IP address.

Unlike traditional CLI chat applications that rely on centralized messaging infrastructure, BLINDWIRE uses Tor Onion Services to provide an alternative connectivity model.

Its security architecture combines three primary components:

- **Tor v3 Onion Services:** Provides onion-routed connectivity between the client and host.
- **OpenSSL TLS:** Establishes an encrypted transport channel.
- **SHA-256 Certificate Fingerprinting:** Allows clients to independently verify the server certificate through an out-of-band trust mechanism.

BLINDWIRE also implements Python-based system orchestration to manage Tor services, configure Onion Service routing, generate cryptographic certificates, and coordinate client/server processes.

The project demonstrates practical applications of network security, applied cryptography, Linux administration, and secure communication design.

## Table of Contents

- [Key Features](#key-features)
- [Demonstrations](#demonstrations)
- [Technical Architecture](#technical-architecture)
- [Security Architecture](#security-architecture)
- [Server Workflow](#server-workflow)
- [Client Workflow](#client-workflow)
- [Cryptographic Specifications](#cryptographic-specifications)
- [Threat Model](#threat-model)
- [Security Considerations](#security-considerations)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Execution](#execution)
- [Project Structure](#project-structure)
- [Implementation Details](#implementation-details)
- [Known Limitations](#known-limitations)
- [Future Development](#future-development)
- [License](#license)
- [Author](#author)

---

## Key Features

| Feature | Implementation |
|---|---|
| Anonymous Connectivity | Tor v3 Onion Services |
| Encrypted Transport | OpenSSL TLS |
| Certificate Generation | RSA-4096 / X.509 |
| Certificate Fingerprinting | SHA-256 |
| Manual Authentication | Out-of-Band Fingerprint Verification |
| Fail-Closed Verification | Rejects fingerprint mismatches |
| Server Hosting | OpenSSL s_server |
| Client Connectivity | OpenSSL s_client |
| Tor Integration | torsocks |
| System Automation | Python subprocess |
| Terminal Interface | Colorama |
| Operating System Integration | Linux service management |

---


## Live Demonstrations

### Server Demo

<p align="center">
  <img src="https://github.com/alpha-bet-404/BLINDWIRE/blob/main/Demo/ServerDemo.gif?raw=true" alt="BLINDWIRE Server Demo" width="900"/>
</p>

<p align="center">
  <i>Server initialization, Tor v3 Onion Service configuration, RSA certificate generation, and SHA-256 fingerprint display.</i>
</p>

---

### Client Demo

<p align="center">
  <img src="https://github.com/alpha-bet-404/BLINDWIRE/blob/main/Demo/ClientDemo.gif?raw=true" alt="BLINDWIRE Client Demo" width="900"/>
</p>

<p align="center">
  <i>Client connection, remote certificate retrieval, SHA-256 fingerprint verification, and encrypted communication.</i>
</p>

---


## Demonstrations

### 01. Server Initialization

<p align="center">
  <img src="https://github.com/alpha-bet-404/BLINDWIRE/blob/main/Demo/ServerDemo.gif?raw=true" alt="BLINDWIRE Server Demonstration" width="900"/>
</p>

The server demonstration showcases:

- Server initialization.
- Tor service management.
- Onion Service configuration.
- RSA certificate generation.
- SHA-256 fingerprint generation.
- TLS listener initialization.
- Onion address retrieval.

### 02. Client Connection

<p align="center">
  <img src="https://github.com/alpha-bet-404/BLINDWIRE/blob/main/Demo/ClientDemo.gif?raw=true" alt="BLINDWIRE Client Demonstration" width="900"/>
</p>

The client demonstration showcases:

- Onion address input.
- Certificate verification selection.
- Remote certificate retrieval.
- SHA-256 fingerprint comparison.
- TLS connection establishment.
- Interactive terminal communication.

---

## Technical Architecture

BLINDWIRE uses a layered communication architecture combining Python orchestration, Tor networking, and OpenSSL-based TLS.

### Architecture Diagram

```text
                 REMOTE CLIENT
                       |
                Python CLI Interface
                       |
                Onion Address Input
                       |
              Certificate Verification
                       |
                 OpenSSL s_client
                       |
                    torsocks
                       |
              +-------------------+
              |                   |
              |     TOR NETWORK   |
              |                   |
              |    Onion Routing  |
              |                   |
              +-------------------+
                       |
                Tor v3 Onion
                   Service
                       |
                Local Port Mapping
                       |
                127.0.0.1:8080
                       |
                OpenSSL s_server
                       |
                TLS Communication
                       |
                  HOST SYSTEM
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| main.py | CLI interface, input processing, and privilege validation |
| tls_chat.py | TLS server/client orchestration and fingerprint verification |
| tor_manager.py | Tor service management and Onion Service configuration |
| OpenSSL | Certificate generation and TLS communication |
| Tor | Onion Service connectivity |
| torsocks | Tor-aware client networking |
| Colorama | Terminal output formatting |

---

## Security Architecture

### 1. Network Privacy — Tor v3 Onion Services

BLINDWIRE uses Tor Onion Services to establish connectivity without requiring the host to expose a conventional public IP address to the connecting client.

The implementation:

- Configures a Tor Hidden Service.
- Maps the Onion Service port to a local TLS listener.
- Retrieves the generated Onion address from the Tor hostname file.
- Uses Tor-aware networking for client connections.

### 2. Transport Encryption — OpenSSL TLS

OpenSSL provides the TLS server and client functionality.

Server-side implementation:

```bash
openssl s_server
```

Client-side implementation:

```bash
torsocks openssl s_client
```

TLS protects application traffic while it travels through the network.

### 3. Certificate Generation — RSA-4096

The server generates a self-signed X.509 certificate and corresponding RSA private key using OpenSSL.

The current implementation specifies:

- RSA key size: 4096 bits.
- Certificate format: X.509.
- Signature digest: SHA-256.
- Certificate validity: 3650 days.
- Private key encryption: Disabled during generation.

The certificate is generated at runtime and stored under /tmp.

### 4. Certificate Fingerprint Verification

BLINDWIRE implements manual certificate authentication using SHA-256 fingerprints.

The server calculates its certificate fingerprint and displays it to the operator.

The client can retrieve the remote certificate and calculate its fingerprint independently.

The two values are then compared.

When verification is enabled:

- Matching fingerprints allow the application to proceed.
- Fingerprint mismatches cause the connection attempt to be aborted.
- Certificate retrieval failures prevent the application from proceeding.

This provides protection against certificate substitution when the expected fingerprint is obtained through a trusted independent channel.

### 5. Fail-Closed Authentication

The fingerprint verification logic follows a fail-closed approach when verification is enabled.

An unexpected certificate must not silently be accepted.

This mechanism is particularly relevant when establishing trust between parties without a conventional certificate authority infrastructure.

---

## Server Workflow

The server initialization process follows these stages:

1. Validate execution privileges.
2. Initialize the command-line interface.
3. Ask whether the existing Onion Service identity should be regenerated.
4. Generate an RSA-4096 private key and self-signed X.509 certificate.
5. Calculate the certificate SHA-256 fingerprint.
6. Start the local OpenSSL TLS listener on 127.0.0.1:8080.
7. Check Tor availability and service status.
8. Configure the Tor Hidden Service.
9. Retrieve the generated .onion hostname.
10. Display the Onion address and certificate fingerprint.
11. Wait for incoming TLS connections.
12. Handle termination and service shutdown.

---

## Client Workflow

The client connection process follows these stages:

1. Validate execution privileges.
2. Initialize the Tor service.
3. Request the server Onion address.
4. Validate the supplied .onion suffix.
5. Ask whether certificate verification should be enabled.
6. Request the expected SHA-256 fingerprint when verification is selected.
7. Establish a preliminary TLS connection through torsocks.
8. Retrieve the remote X.509 certificate.
9. Calculate its SHA-256 fingerprint.
10. Compare the received and expected fingerprints.
11. Abort when verification fails.
12. Continue using the TLS client process after successful verification.

---

## Cryptographic Specifications

| Parameter | Current Implementation |
|---|---|
| Asymmetric Algorithm | RSA |
| RSA Key Length | 4096 bits |
| Certificate Standard | X.509 |
| Certificate Type | Self-Signed |
| Certificate Fingerprint | SHA-256 |
| Certificate Validity | 3650 days |
| TLS Implementation | OpenSSL |
| Onion Service Version | Tor v3 |

**Note:** The exact negotiated TLS protocol version and cipher suite are determined by the installed OpenSSL configuration and have not been independently verified as fixed values in the application.

---

## Threat Model

BLINDWIRE addresses selected network-level security threats through layered security controls.

| Threat | Mitigation | Coverage |
|---|---|---|
| Passive Network Sniffing | TLS | Protected in transit |
| Conventional Public IP Exposure | Tor Onion Services | Reduced |
| Malicious Relay Payload Inspection | TLS | Protected in transit |
| Certificate Substitution | SHA-256 Fingerprint Verification | Mitigated when enabled |
| Unauthorized Certificate Replacement | Out-of-Band Authentication | Detectable |
| Endpoint Compromise | No complete mitigation | Out of scope |
| Traffic Correlation | No complete mitigation | Residual risk |
| Malicious Host | No complete mitigation | Residual risk |

### Trust Model

The security of the authentication mechanism depends on:

- The integrity of the server's private key.
- The authenticity of the exchanged fingerprint.
- The security of the client and server endpoints.
- Correct Tor and OpenSSL configuration.
- Users enabling certificate verification.

---

## Security Considerations

BLINDWIRE is an educational implementation and should not be considered a formally audited secure messaging platform.

The following considerations are important:

**Transport Encryption vs. End-to-End Encryption**

TLS terminates at the server-side OpenSSL process. Consequently, the host endpoint can access the communication plaintext. The current implementation does not provide an independent application-level end-to-end encryption protocol.

**Optional Certificate Verification**

Fingerprint verification is currently optional. Choosing not to verify the server certificate removes the additional authentication protection provided by manual pinning.

**Private Key Storage**

The generated private key is stored in /tmp and is created without passphrase protection. This requires careful consideration of local filesystem permissions and endpoint security.

**Certificate Lifetime**

The generated certificate has a configured validity period of 3650 days. Certificate rotation and persistent identity management are not implemented as a complete lifecycle system.

**System-Level Operations**

The application requires elevated privileges and modifies the system Tor configuration. Users should inspect system changes before execution.

**Metadata Exposure**

Tor provides onion-routed connectivity but does not guarantee protection against every form of traffic analysis, endpoint observation, or traffic correlation.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and orchestration |
| OpenSSL | TLS communication and certificate management |
| Tor | Onion networking |
| Tor v3 | Onion Service addressing |
| torsocks | Tor-aware client connectivity |
| Colorama | Terminal interface |
| Linux | Operating system integration |
| subprocess | External process management |

---

## Prerequisites

### Supported Environment

- Kali Linux.
- Debian-based Linux distributions.
- Python 3.8 or newer.
- Root privileges for the current service-management implementation.

### Required Packages

- tor
- torsocks
- openssl
- python3
- python3-pip

### Python Dependencies

- colorama

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/alpha-bet-404/BLINDWIRE.git
```

### 2. Navigate to the Application Directory

```bash
cd BLINDWIRE/BLINDWIRE
```

### 3. Install System Dependencies

```bash
sudo apt update

sudo apt install -y \
    tor \
    torsocks \
    openssl \
    python3 \
    python3-pip
```

### 4. Install Python Dependencies

```bash
python3 -m pip install colorama
```

---

## Execution

Start the application with elevated privileges:

```bash
sudo python3 main.py
```

### Available Modes

```text
[1] Open Server
[2] Connect To Server
```

### Hosting a Server

1. Select option 1.
2. Choose whether to regenerate the Onion Service identity.
3. Wait for certificate generation and Tor configuration.
4. Record the displayed Onion address.
5. Record the SHA-256 certificate fingerprint.
6. Share the connection details through a trusted independent channel.

### Connecting to a Server

1. Select option 2.
2. Enter the server's .onion address.
3. Enable certificate verification.
4. Enter the expected server fingerprint.
5. Wait for the certificate verification process.
6. Continue after successful verification.

**Recommendation:** Always enable certificate verification and authenticate the fingerprint through a separate trusted channel.

---

## Project Structure

```text
BLINDWIRE/
│
├── BLINDWIRE/
│   ├── main.py
│   ├── tls_chat.py
│   └── tor_manager.py
│
├── Demo/
│   ├── ServerDemo.gif
│   └── ClientDemo.gif
│
├── LICENSE
└── README.md
```

---

## Implementation Details

### Process Orchestration

Python's subprocess module is used to coordinate external security utilities.

The implementation integrates:

- OpenSSL certificate generation.
- OpenSSL TLS server initialization.
- OpenSSL TLS client connections.
- Remote certificate extraction.
- SHA-256 fingerprint calculation.
- Tor service lifecycle operations.

### Tor Configuration Management

The application modifies /etc/tor/torrc to configure the Onion Service.

The configured mapping is:

```text
HiddenServiceDir /var/lib/tor/onion
HiddenServicePort 443 127.0.0.1:8080
```

The Onion Service hostname is retrieved from:

```text
/var/lib/tor/onion/hostname
```

### Certificate Verification Logic

The client normalizes the expected and actual SHA-256 fingerprints by removing colon separators and converting them to uppercase before comparison.

This allows consistent comparison between the user-provided fingerprint and OpenSSL output.

---

## Known Limitations

The current implementation has several areas that require additional engineering before production use:

- Certificate verification is optional rather than mandatory.
- No independent application-level end-to-end encryption layer.
- No automated certificate rotation or persistent trust store.
- No formal message protocol or explicit message framing layer.
- Limited connection timeout and recovery handling.
- System configuration changes require elevated privileges.
- Private key storage requires hardening.
- No automated unit or integration test suite is currently documented.
- No formal third-party security audit has been performed.

These limitations define the current research scope and provide clear directions for future improvements.

---

## Future Development

Potential improvements include:

- [ ] Mandatory certificate verification by default.
- [ ] Secure private key storage and permissions.
- [ ] Certificate lifecycle and rotation management.
- [ ] Application-level end-to-end encryption independent of TLS.
- [ ] Explicit message framing and protocol validation.
- [ ] Improved connection timeout handling.
- [ ] Safer system configuration management.
- [ ] Structured logging with sensitive-data redaction.
- [ ] Unit and integration testing.
- [ ] Automated security regression testing.
- [ ] CI pipeline integration.
- [ ] Cross-platform support.

---

## License

This project is distributed under the MIT License.

See [LICENSE](LICENSE) for additional information.

---

## Author

**ALPHA-BET**

Cybersecurity | Network Security | Python Development | Infrastructure Security

- GitHub: https://github.com/alpha-bet-404
- Repository: https://github.com/alpha-bet-404/BLINDWIRE

---

<p align="center">
  <b>BLINDWIRE</b>
  <br/>
  <i>Privacy-Oriented Networking. Cryptographic Trust. Secure Communication.</i>
  <br/><br/>
  <sub>Designed and developed as a cybersecurity research and educational project.</sub>
</p>
