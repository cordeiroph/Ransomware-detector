# Ransomware Detector (macOS & Windows)

## Overview

Ransomware Detector is a cross-platform security application designed to
detect and analyze ransomware-like behavior on both macOS and Windows
systems in real time.

On macOS, the project leverages Apple's Endpoint Security framework to
monitor low-level system activity. On Windows, it uses native system
APIs to observe file system and process behavior. The application
enables early detection of suspicious patterns such as mass file
modification, encryption-like activity, and abnormal process behavior.

This project is intended for security research, prototyping, and the
development of endpoint protection techniques.

------------------------------------------------------------------------

## Features

-   Cross-platform support:
    -   macOS (Endpoint Security framework)
    -   Windows (native system APIs)
-   Real-time monitoring of file system activity:
    -   File read, write, rename, and delete events
-   Detection of suspicious behaviors:
    -   Rapid file modifications
    -   High-volume file changes within short time windows
    -   Patterns consistent with ransomware encryption
-   Process correlation:
    -   Associate file activity with originating processes
    -   Identify potentially malicious executables
-   Extensible policy engine:
    -   Define rules for detection and alerting
-   Local-first processing:
    -   All analysis is performed on-device

------------------------------------------------------------------------

## Architecture

The application follows a modular and cross-platform design:

-   **Platform-specific collectors**
    -   macOS: System Extension using Endpoint Security
    -   Windows: Native monitoring components
-   **Event Processing Engine**
    -   Normalizes and processes events across platforms
-   **Policy Engine**
    -   Applies detection logic and behavioral analysis
-   **Optional Backend / Telemetry Layer**
    -   Sends minimal, security-relevant data if enabled

------------------------------------------------------------------------

## Use Case

Detect ransomware-like activity, including:

-   Unauthorized bulk file modifications
-   Rapid file overwrite or encryption patterns
-   Suspicious processes interacting with large numbers of files

The goal is to provide visibility into potentially malicious behavior
and enable defensive responses across operating systems.

------------------------------------------------------------------------

## Privacy & Security

-   Monitoring is limited to security-relevant system events
-   No unnecessary personal data is collected
-   Processing is performed locally by default
-   Any telemetry (if enabled) is minimal and focused on security
    insights only

------------------------------------------------------------------------

## Project Status

This project is currently under active development as part of security
research and prototyping efforts. The goal is to evolve it into a robust
cross-platform endpoint protection tool.

------------------------------------------------------------------------

## Requirements

-   macOS (latest versions recommended)
-   Windows 10/11
-   Special entitlements required for Endpoint Security (macOS)
-   Appropriate permissions for system monitoring on Windows
-   Developer account for macOS development

------------------------------------------------------------------------

## Disclaimer

This project is intended for educational and defensive security purposes
only. It should not be used for offensive or intrusive monitoring.

------------------------------------------------------------------------

## Future Work

-   Advanced behavioral detection models
-   Improved false positive reduction
-   Real-time response (blocking/quarantine)
-   Unified cross-platform policy engine improvements
-   Integration with cloud-based analysis systems

------------------------------------------------------------------------

## Author

Pedro Cordeiro\
Senior Software Engineer -- macOS & Systems Security

------------------------------------------------------------------------

## License

MIT License
