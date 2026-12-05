# BLINDWIRE

> **Zero-trust, anonymous P2P CLI messaging over Tor v3 Hidden Services & OpenSSL TLS.**



[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](#prerequisites)
[![Tor](https://img.shields.io/badge/Tor-v3%20Onion%20Service-7D4698?style=flat-square&logo=tor-project&logoColor=white)](#core-architecture--security-design)
[![TLS](https://img.shields.io/badge/Encryption-OpenSSL%20TLS-721412?style=flat-square&logo=openssl&logoColor=white)](#core-architecture--security-design)
[![License](https://img.shields.io/badge/Status-Research%20%26%20Educational-2ea44f?style=flat-square)](#legal-disclaimer--liability-waiver)

**BLINDWIRE** is an anonymous, end-to-end encrypted peer-to-peer CLI communication tool engineered over **Tor Hidden Services (v3 Onion Services)** and **TLS (OpenSSL)**. It eliminates central servers, user accounts, metadata logging, and IP exposure—requiring out-of-band **SHA-256 certificate fingerprint pinning** to defeat Man-in-the-Middle (MITM) attacks on the Tor network.

---

## Demo

<p align="center">
  <img src="https://github.com/alpha-bet-404/BLINDWIRE/blob/main/Demo/Demo.gif?raw=true" alt="BLINDWIRE Demo" width="850" />
</p>

---

## Core Architecture & Security Design

| Layer | Technology | Security Role |
| :--- | :--- | :--- |
| **Anonymity & Routing** | Tor Hidden Service (`v3 .onion`) + `torsocks` | Conceals both client and server IP addresses; routes all TCP traffic exclusively through the Tor network. |
| **Transport Encryption** | OpenSSL (`TLS` + `X.509` self-signed certificates) | Provides end-to-end encrypted communication inside the Tor circuit so exit/guard nodes cannot inspect payload data. |
| **MITM Mitigation** | Out-of-Band `SHA-256` Fingerprint Verification | Forces strict client-side validation of the server's `X.509` certificate digest before establishing an interactive session. |
| **Control Plane** | Python 3 (`subprocess`, `colorama`) | Automates Tor service and Hidden Service setup, `.onion` token validation, ephemeral certificate generation, and clean teardown. |

---

## How It Works

1. **Host Mode (Server):**
   - Automatically checks, configures, and starts the local Tor daemon and Hidden Service (`v3 .onion`).
   - Generates an ephemeral `RSA` key pair and self-signed `X.509` certificate using OpenSSL.
   - Computes and displays the server's **SHA-256 certificate fingerprint** alongside its `.onion` hidden service address.
   - Listens locally on port `443` via `openssl s_server` mapped to the Tor Hidden Service.

2. **Client Mode (Peer):**
   - Validates `.onion` address syntax and routes connections through `torsocks`.
   - When verification is enabled, performs a pre-flight TLS handshake to extract the remote certificate (`openssl s_client` → `openssl x509 -fingerprint -sha256`).
   - Normalizes and compares the remote digest against the user-supplied expected fingerprint.
   - **Fail-Closed Policy:** Immediately aborts execution (`sys.exit()`) on any fingerprint mismatch or retrieval failure before opening an interactive channel.

---

## Prerequisites

- **OS:** Kali Linux / Debian-based Linux distribution
- **System Packages:** `tor`, `torsocks`, `openssl`
- **Python:** Python 3.8+
- **Python Libraries:** `colorama`

```bash
sudo apt update && sudo apt install -y tor torsocks openssl python3-pip
pip install colorama
```

---

## Usage

Run the tool with root privileges (required for managing the Tor service and Hidden Service directories):

```bash
sudo python3 main.py
```

### Workflow Example

- **On Host:** Select **Server Mode**—BLINDWIRE prepares the Tor Hidden Service automatically, displays the generated `.onion` address and **SHA-256 Fingerprint**, and starts listening. Share both over a trusted out-of-band channel.
- **On Client:** Select **Client Mode**, paste the `.onion` address, choose `y` to verify the certificate, and paste the host's **SHA-256 Fingerprint**. Once verified, encrypted CLI messaging starts immediately.

---

## Security Threat Model

- **What BLINDWIRE Protects Against:** IP correlation, passive network sniffing, malicious Tor relay eavesdropping (via TLS layer), and active MITM certificate substitution (when SHA-256 verification is enforced).
- **Operational Security (OpSec):** Always verify the SHA-256 fingerprint over a separate authenticated channel. Skipping verification (`n`) leaves the session vulnerable to active interception.

---

## Legal Disclaimer & Liability Waiver

- **Educational & Authorized Use Only:** BLINDWIRE is designed and released strictly for educational, cybersecurity research, privacy study, and authorized testing purposes.
- **No Liability:** The author (**ALPHA-BET**) assumes **zero responsibility or legal liability** for any misuse, unlawful activity, unauthorized access, data loss, or direct/indirect damages resulting from the use or inability to use this software.
- **User Responsibility:** By downloading, running, or modifying this
