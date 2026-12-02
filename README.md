# ELEC-H550-Embedded-System-Security-Project-2026-2027

Academic project for the ELEC-H550 (Embedded System Security) course at the Ecole Polytechnique de Bruxelles (ULB).

This repository reproduces the **StrandHogg 1** and **StrandHogg 2** Android task-hijacking vulnerabilities in a controlled local environment for **educational purposes only**. It contains the proof-of-concept (PoC) apps used to demonstrate the attacks with everything needed to run and observe them on a local machine (a target app, two attacker apps, a capture server and sample logs).

## Project structure

| Path | Content |
|---|---|
| `SecureBank/` | Target Android app ("legitimate" app hijacked by the attacker apps) |
| `strandhogg_1_attacker/` | Attacker Android app exploiting the StrandHogg 1 vulnerability |
| `strandhogg_2_attacker/` | Attacker Android app exploiting the StrandHogg 2 vulnerability |
| `capture_server/` | Python HTTP server (`server.py`) that receives and displays data exfiltrated by the PoCs |
| `logcat_captures/` | Sample `logcat` dumps illustrating each step of the attacks |

`SecureBank/`, `strandhogg_1_attacker/` and `strandhogg_2_attacker/` are each a standalone Gradle/Android Studio project (own Gradle wrapper, `settings.gradle.kts`, etc.).

## Running the project

### 1. Start the capture server

```sh
cd capture_server
python server.py
```

It listens on `http://127.0.0.1:8080` and displays the captured data.

### 2. Open and run the Android projects

In Android Studio, open `SecureBank/`, `strandhogg_1_attacker/` and `strandhogg_2_attacker/` as three separate projects (`File > Open...`) then install them on an emulator or device (work until SDK 29 for StrandHogg 1 and SDK 28 for StrandHogg 2).

### 3. Reproduce the attack

Launch the target app (`SecureBank`) first, then the matching attacker app (`strandhogg_1_attacker` or `strandhogg_2_attacker`) to trigger the hijack and observe the exfiltrated data on the capture server and in `logcat`.
