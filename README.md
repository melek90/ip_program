# IP & Network Analyzer

A Python program to analyze IPv4 networks, IP addresses, and subnets.  
This tool provides detailed information about an IP address, its class, type (public/private), network details, broadcast address, usable hosts, and more. It also includes optional features like subnet splitting, progress bars, and execution time measurement.

---

## Features

- Analyze any IPv4 address with subnet (CIDR notation).
- Determine IP class (A, B, C, D, E) based on the first octet.
- Identify IP type:
  - Public
  - Private
  - Loopback
  - Multicast
- Display network information:
  - Network address
  - Subnet mask
  - Broadcast address
  - Usable host addresses
- Optional subnet splitting based on:
  - Number of desired subnets
  - Subnet mask
- Progress bar while writing large outputs to `output.txt`.
- Measures execution time for the analysis.
- Fully automated longhand (expanded) IP and subnet representation.
- Safe handling of large networks with optional host listing.

---

## Installation

1. Make sure you have Python 3.x installed.
2. Install dependencies:

```bash
pip install tqdm
