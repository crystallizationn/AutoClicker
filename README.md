# Auto Clicker

<p align="center">
  <img src="https://github.com/user-attachments/assets/6320dafc-911e-43c5-97d3-cb0cfa634c26" alt="Auto Clicker Icon" width="128" height="128" />
  <br />
  <strong>Auto Clicker Application (Available for macOS and Windows)</strong>
</p>

Auto Clicker application that simulates clicks when you hold down a designated mouse button.  
Has a configurable CPS setting, as well as a click duty cycle for those who want it.  

## Installation & Setup

Go to the `GitHub Releases` page (or just **Releases**) on the right sidebar of this repository, and find **versions v1.0.0 or more.**  
From the `Assets` section, download the correct files for your operating system (i.e .dmg for macOS, .exe for Windows).  

---

### macOS

Open the `.dmg` file and drag the Auto Clicker app into the Applications folder.  
If macOS blocks you from opening the app, open **System Settings > Privacy & Security** and allow the app to run.  

---

### Windows

Open the `.exe` file and double-click it.
If Windows SmartScreen displays a warning,  
confirm that the file came from the project's Releases page before choosing **More info > Run anyway**.  

> [!IMPORTANT]
> **Grant any requested device/input control access so it can auto-click continuously to the selected mouse button.**  

## Configuration

Clicks per second (CPS) measures the frequency of mouse clicks over time,  
while click duty cycle measures the ratio of time the mouse button is held down versus released during each click.  
Both of them define both the speed and the physical rhythm of automated or manual clicking.  

```text
(CPS = Clicks ÷ Seconds)  
Duty Cycle (%) = (Hold Time / (Hold Time + Release Time)) * 100  
```

## Developer Notes

Made with love by @Crystallization (@crystallizationn).  

Package Versions:

* `pynput>=1.7.6`  
* `pillow==13.0.0`  
