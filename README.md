<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=1,6&height=200&section=header&text=Network%20Forensics&fontSize=60&fontColor=fff&animation=fadeIn&fontAlignY=35" width="100%"/>
</div>

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com/?lines=Network+Forensics+Analysis+Toolkit;Packet+Capture+%7C+Traffic+Reconstruction;Protocol+Dissection+%7C+Intrusion+Investigation;%22Follow+the+packets%2C+find+the+truth%22&center=true&width=800&height=55&color=00D2FF&vCenter=true&size=16&pause=1200">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scapy-4B8BBE?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/tshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
</p>

---

## 🌐 Overview

Network Forensics is a **comprehensive toolkit for analyzing network traffic**, reconstructing security incidents, and investigating intrusions through packet-level analysis.

### Features

- **Packet Capture Analysis** — Deep inspection of PCAP/PCAPNG files
- **Protocol Dissection** — HTTP, DNS, TLS, SMB, and 50+ protocols
- **Traffic Reconstruction** — Rebuild sessions, files, and communications
- **Anomaly Detection** — Statistical analysis for suspicious patterns
- **Timeline Generation** — Create chronological event timelines
- **Export Reports** — PDF, CSV, JSON evidence packages

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/janderik/network-forensics.git
cd network-forensics

# Install dependencies
pip install -r requirements.txt

# Analyze a PCAP file
python nforensics.py -f capture.pcap -o report.html
```

### Docker

```bash
docker-compose up -d
```

---

## 📂 Project Structure

```
network-forensics/
├── parsers/              # Protocol dissectors
├── analyzers/            # Traffic analysis engines
├── reconstructors/       # Session and file reconstruction
├── exporters/            # Report and evidence export
├── signatures/           # Intrusion detection signatures
├── web/                  # Web analysis interface
├── tests/                # Test suite
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,1&height=120&section=footer"/>
</div>
