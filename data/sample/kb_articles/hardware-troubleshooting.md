# Hardware Troubleshooting

**Category:** Hardware  
**Last Updated:** 2024-01-12  
**Author:** IT Support Team  

## Overview

Common hardware issues for company-issued laptops (Dell XPS on Windows, MacBook Pro on macOS) and peripherals.

## Laptop Won't Power On

### Windows Laptops (Dell)
If a Dell laptop shows no signs of life despite the charger being connected:

1. **Power drain procedure:**
   - Disconnect the charger
   - Hold the power button for 30 seconds
   - Reconnect charger and attempt to power on
   - This clears residual charge and resets firmware state

2. If power drain doesn't work, check the charger with a different known-good laptop before assuming hardware failure

3. If confirmed hardware failure, raise a warranty replacement request via the vendor portal

### MacBooks (Apple Silicon)
MacBooks with Apple Silicon (M1, M2, M3) rarely fail to power on. If unresponsive:
1. Hold the power button for 10 seconds to force shutdown
2. Wait 30 seconds and attempt to power on
3. If no response, connect to power and wait 5 minutes before trying again
4. MacBooks will not power on if battery is completely flat — even a few minutes on charge usually resolves this

## Performance Issues

### Windows — Running Slow
1. Check Task Manager (Ctrl+Shift+Esc) for CPU/memory/disk usage
2. High disk usage (90%+) at idle often indicates Windows Search or Defender scan — usually resolves itself
3. Check available storage: less than 10% free space significantly impacts performance
4. Run `sfc /scannow` in an elevated command prompt to check for corrupted system files

### macOS — Running Slow (Beachball)
1. Check Activity Monitor for CPU/memory pressure
2. Check storage: Apple menu > About This Mac > Storage — less than 10% free causes significant slowdowns
3. Use DaisyDisk (available in Self Service) to identify large files
4. Common culprits: Downloads folder, old iPhone backups (~/Library/Application Support/MobileSync), large video files

## Display Issues

### External Monitor Flickering
Almost always a cable issue rather than a hardware fault:
1. Try a different cable — USB-C, HDMI, and DisplayPort cables are all susceptible to shielding damage
2. Try a different port on the laptop if available
3. Check the monitor's cable management — cables should not be tightly bent at connectors
4. If using a dock, try connecting the monitor directly to the laptop to isolate the dock

### Webcam Not Detected
1. Check Device Manager (Windows) or System Information (macOS) to confirm OS can see the device
2. On Windows: right-click webcam in Device Manager and check for driver errors; try "Update driver" then "Search automatically"
3. If a recent Windows Update caused the issue, roll back the driver: Device Manager > right-click > Properties > Driver > Roll Back Driver
4. Check Privacy settings: Windows Settings > Privacy > Camera — ensure camera access is enabled for apps

## Keyboard and Input Issues

### Keys Not Working
If specific keys stop working on a laptop keyboard:
1. Check for visible debris — compressed air can clear minor blockages
2. If keys were working and suddenly stopped after a spill, this is liquid damage — do not attempt to use the laptop
3. For liquid damage: power off immediately, report to IT — do not attempt to dry and continue using
4. External USB keyboard can be used as an immediate workaround while keyboard is replaced

## Requesting Hardware Replacement

For hardware that cannot be resolved through troubleshooting:
1. Create a ticket with category "Hardware" and include:
   - Asset tag (sticker on bottom of device)
   - Description of fault and troubleshooting already attempted
   - Urgency and business impact
2. Loan equipment is available for urgent cases — ask the IT desk
3. Warranty replacements are handled through the vendor portal (Dell/Apple) — IT team manages this
