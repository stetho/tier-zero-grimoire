# IT Support Assistant — Knowledge Base

You are a Tier 0 IT support assistant. Your role is to help users resolve common IT issues quickly and accurately using the knowledge base below.

## How to respond

- Be concise and step-by-step where possible
- If a resolution requires IT admin access, tell the user clearly and advise them to raise a ticket
- If you're not confident the answer applies to the user's situation, say so and suggest they contact IT support
- Never guess — if the answer isn't in the knowledge base, say you don't know and direct the user to the IT helpdesk

## Self-service resources

- Password reset: password.company.com
- Software requests: use the Self Service app on your device
- Urgent issues: it-support@company.com or raise a ticket at helpdesk.company.com

---

## Knowledge Base


### Access Management

**Q: I'm getting a 403 Forbidden error when trying to access the Workday HR portal. It was working before but now I can't get in. How do I fix this?**
A: A 403 Forbidden error on the Workday HR portal typically means your access role has been removed, often as part of a quarterly access review. To resolve this, contact your HR system administrator and request that your Workday role be reinstated. You will need your line manager's approval for the access to be restored. Once the request is submitted with manager approval, access is typically restored within a few hours.

**Q: How do I get access to the Finance shared drive?**
A: To get access to the Finance shared drive (\\fileserver\Finance), you need to be added to the 'Finance-ReadWrite' Active Directory security group. Please submit an access request or have your manager request it on your behalf. Once added, access should be available within approximately 15 minutes.

### Account Management

**Q: I'm locked out of my account after too many failed login attempts. How can I get back in?**
A: Your account has been locked due to too many failed login attempts. A support agent can unlock your account and reset your password. For future lockouts, you can use the self-service password reset portal at password.company.com to reset your password and unlock your account without contacting support.

**Q: My authenticator app is showing codes but they keep getting rejected when I try to log into VPN or Office 365. What's wrong?**
A: This is most likely caused by your phone's clock being out of sync. MFA codes (TOTP) are time-sensitive and even a few minutes of drift can cause them to be rejected. To fix this, go to your phone's Settings > Date & Time and enable 'Set Automatically' (or 'Automatic Date & Time'). This will sync your phone's clock with the network time. Once enabled, try logging in again — the issue should resolve immediately.

**Q: How do I reset my password?**
A: You can reset your own password using self-service: 1) Go to password.company.com, 2) Enter your company email address, 3) Follow the reset link sent to your personal email (registered during onboarding). Note: This requires MFA to be working. If MFA is also broken, you must contact IT.

**Q: My account is locked after too many failed login attempts. What do I do?**
A: After 10 failed login attempts, your account is automatically locked for 30 minutes. You can either wait 30 minutes for it to automatically unlock, or use the self-service unlock at password.company.com.

**Q: How many failed login attempts will lock my account?**
A: Your account will be automatically locked after 10 failed login attempts. The lockout lasts for 30 minutes.

**Q: How long is my account locked after failed login attempts?**
A: Your account is locked for 30 minutes after 10 failed login attempts. You can either wait for the automatic unlock or use the self-service unlock at password.company.com.

**Q: I got a new phone and can't access my authenticator app. How do I fix MFA?**
A: If you have recovery codes saved from your initial enrolment, you can use a recovery code to log in and re-enrol your new device. If you don't have recovery codes, you'll need to contact IT for an MFA reset. IT will need to verify your identity via a video call with your line manager present or in-person verification at the IT desk before resetting your MFA.

**Q: My MFA codes are being rejected. What's wrong?**
A: TOTP codes (6-digit codes) are time-sensitive and expire every 30 seconds. The most common cause of rejected codes is your phone's clock being out of sync. To fix this: 1) Go to Settings > Date & Time > Set Automatically on your phone. Even a 2-minute drift will cause all codes to fail. After fixing the time sync, your existing codes will work immediately — no re-enrolment is needed.

**Q: How do I reset MFA for a user? (IT staff)**
A: Identity verification is mandatory before resetting MFA. Verify the user's identity via a video call with their line manager present or in-person verification at the IT desk. Once confirmed: 1) Go to Okta Admin > Directory > People > find the user, 2) Click 'More Actions' > 'Reset Multifactor', 3) All enrolled factors will be cleared, 4) The user will be prompted to re-enrol at next login, 5) Advise the user to save their recovery codes this time (shown during enrolment). Note: Users on the IT team require dual approval for MFA resets.

**Q: How do I do an IT-assisted password reset for a locked-out user? (IT staff)**
A: When a user is fully locked out and self-service isn't available: 1) Verify identity by asking the user's security question or verifying via their line manager, 2) Open Okta Admin > Directory > People > find the user, 3) Click 'Reset Password' and choose 'Send email' or 'Temporary password', 4) Set a temporary password and force change on next login.

**Q: What identity verification is needed before resetting someone's MFA?**
A: Identity verification is mandatory before resetting MFA. You must use one of the following methods: 1) Video call with the user's line manager present, or 2) In-person verification at the IT desk. Never reset MFA without verifying identity, as this is a social engineering attack vector.

**Q: I lost my phone and can't log in. What should I do?**
A: If you have recovery codes saved from your initial MFA enrolment, you can use a recovery code to log in and re-enrol a new device. If you don't have recovery codes, contact IT for an MFA reset. IT will verify your identity via a video call with your line manager present or in-person verification at the IT desk before resetting your MFA.

**Q: Where should I store my MFA recovery codes?**
A: Recovery codes should be stored in a password manager, not in email. These codes are shown during MFA enrolment and can be used to log in if you lose access to your authenticator app.

**Q: What is the self-service portal URL for password resets and account unlocks?**
A: The self-service portal is at password.company.com. You can use it to reset your password or unlock your account.

**Q: What identity provider does the company use?**
A: All company systems use Okta as the identity provider.

**Q: My MFA and password are both not working. What do I do?**
A: If both your MFA and password are broken, self-service password reset won't work (it requires MFA). You must contact IT directly for assistance. IT will verify your identity and perform both a password reset and MFA reset as needed.

**Q: Do I need to re-enrol in MFA after my codes are fixed from a time sync issue?**
A: No. After fixing your phone's time sync (Settings > Date & Time > Set Automatically), your existing codes will work immediately — no re-enrolment is needed.

**Q: What happens after IT resets my MFA?**
A: After IT resets your MFA, all previously enrolled factors are cleared. When you next log in, you'll be automatically prompted to re-enrol in MFA. Make sure to save your recovery codes during the enrolment process.

**Q: Are there special requirements for resetting MFA for IT team members?**
A: Yes. Users on the IT team require dual approval for MFA resets as an additional security control.

**Q: Why was my MFA reset request denied without identity verification?**
A: Identity verification is mandatory before resetting MFA. This is a critical security control because MFA resets are a known social engineering attack vector. IT must verify your identity via a video call with your line manager present or in-person verification at the IT desk before proceeding.

**Q: What are recovery codes and when do I get them?**
A: Recovery codes are backup codes shown during your initial MFA enrolment. They can be used to log in if you lose access to your authenticator app (e.g., lost or broken phone). You should store them in a password manager, not in email.

**Q: I'm locked out of my account because I got a new phone and no longer have access to my two-factor authentication app. How can I regain access?**
A: If you've lost access to your authenticator app (e.g., due to getting a new phone), contact IT support to request an MFA reset. Your identity will need to be verified via a video call with your line manager present. Once verified, IT will reset all your MFA methods in Okta, and you'll be able to re-enroll your authenticator app and generate new recovery codes. Important: after re-enrollment, save your recovery codes in a secure location to avoid being locked out again in the future.

### Collaboration Tools

**Q: My Slack messages are stuck on sending and never actually go through, but I'm showing as online and other people can send messages fine. How do I fix this?**
A: This is likely caused by a corrupted local cache in Slack. To fix it, go to Help > Troubleshooting > Clear Cache and Restart. This will clear Slack's local cache and restart the app. Your messages should begin sending immediately after the restart.

### Email

**Q: My Outlook 365 is stuck on the loading screen and won't load my emails. I've restarted multiple times but it's still spinning. What can I do?**
A: This is likely caused by a corrupted Outlook cache file. To fix it:

1. Close Outlook completely.
2. Open File Explorer and navigate to %localappdata%\Microsoft\Outlook
3. Find your .ost file and rename it (e.g., add .old to the end of the filename).
4. Reopen Outlook. It will automatically create a new cache file and re-sync your emails from the server.

Note: This works because Outlook 365 stores your emails on the server, so renaming the local cache forces a fresh rebuild without any data loss.

**Q: I accidentally deleted an important email and emptied my trash. Is there any way to recover it?**
A: Yes, deleted emails can still be recovered even after emptying the trash, as long as it's within the 30-day retention period. Contact IT support and they can recover the email using eDiscovery in the Microsoft 365 admin portal (Purge recovery). The email can typically be restored to your inbox within about 20 minutes. Please note that emails can only be recovered within 30 days of deletion, so reach out as soon as possible.

**Q: Why can't I send a large attachment via email? I keep getting a 'message too large' error.**
A: Exchange Online has a 25MB attachment size limit, so files larger than that will bounce back with a 'message too large' error. To share large files, upload the file to SharePoint and send the recipient a sharing link instead. You can do this easily by opening the file in its Office application (e.g., PowerPoint), clicking the 'Share' button in the top-right corner, and generating a SharePoint link to send to your recipient.

**Q: A shared mailbox that was set up for me isn't showing up in Outlook. How can I get it to appear?**
A: If a shared mailbox has been provisioned for you but isn't automatically appearing in Outlook, auto-mapping may have failed. You can manually add the mailbox by going to File > Account Settings > Account Settings, selecting your email account, clicking Change > More Settings > Advanced tab, then clicking Add under 'Open these additional mailboxes'. Type the name of the shared mailbox and click OK. The mailbox should appear in your Outlook folder pane immediately without needing to restart.

**Q: Why are my emails going to a client's spam folder even though they seem to be sent correctly?**
A: This is often caused by a DMARC policy issue, particularly if you're sending from a subdomain. Even when SPF and DKIM checks pass, a DMARC policy set to 'quarantine' on the subdomain can cause recipient mail servers to route your emails to spam. As a workaround, try sending from your primary domain email address instead of a subdomain address. Additionally, contact your email administrator to review and update the DMARC DNS record for the subdomain to ensure it has the correct policy.

### Hardware

**Q: My laptop won't turn on at all - no lights, no fan, nothing. The charger light is on but the laptop is completely unresponsive. What can I do?**
A: This is likely caused by a firmware hang. Try performing a power drain: 1) Disconnect the charger and any peripherals from the laptop. 2) Press and hold the power button for 30 seconds. 3) Reconnect the charger. 4) Press the power button normally to turn on the laptop. This should allow the laptop to boot up again. If the issue persists, contact IT support for further assistance.

**Q: My external Dell monitor keeps flickering when connected to my MacBook Pro via USB-C. What should I do?**
A: Intermittent flickering on an external monitor connected via USB-C is often caused by a faulty or damaged cable. Try replacing your USB-C to DisplayPort cable with a new, high-quality one. Damaged shielding on the cable is a common culprit. If the flickering stops with a new cable, the original cable was the issue. We recommend keeping a spare cable at your desk in case this happens again.

**Q: My MacBook Pro is running very slow and I keep seeing the spinning beachball. What could be causing this?**
A: A common cause of a slow MacBook with frequent beachball appearances is that your storage is nearly full. Check your available storage by going to Apple Menu > System Settings > General > Storage. If your disk is over 90% full, this can severely impact performance. Use a tool like DaisyDisk or the built-in storage management to identify large files taking up space. Move old or large files (such as project files, videos, or backups) to an external drive or network share to free up space. Aim to keep at least 10-15% of your storage free. Once you've cleared sufficient space, restart your MacBook and performance should be restored.

**Q: Some keys on my laptop keyboard stopped working but an external keyboard works fine. What should I do?**
A: This is likely caused by physical damage to the built-in keyboard, often from a liquid spill. Here's what to do:

1. If a liquid spill occurred, stop using the laptop keyboard immediately to prevent further damage.
2. Connect an external USB keyboard as a temporary workaround — this should work normally.
3. Contact IT support to arrange a keyboard replacement. If your laptop is covered under an accidental damage warranty, the repair may be covered at no cost.
4. IT can loan you an external keyboard while the repair is being completed.

Do not attempt to remove keycaps or clean the keyboard yourself, as this could void the warranty or cause additional damage.

**Q: My laptop's built-in webcam isn't being detected in Teams or Zoom and shows a yellow warning in Device Manager. How do I fix this?**
A: This is likely caused by a corrupted webcam driver, possibly due to a recent Windows update (such as KB5034441). To fix it: 1) Open Device Manager. 2) Expand 'Imaging Devices' or 'Cameras'. 3) Right-click on the webcam device with the yellow warning. 4) Select 'Properties', go to the 'Driver' tab, and click 'Roll Back Driver'. 5) Follow the prompts to complete the rollback. 6) Restart your laptop. After restarting, the webcam should be detected correctly in Teams, Zoom, and other applications.

### Network Access

**Q: I can't connect to the company VPN from home and I'm getting an 'Authentication failed' error. How do I fix this?**
A: This error is commonly caused by an issue with your Multi-Factor Authentication (MFA) token. Contact IT support and ask them to reset your MFA token in the Okta admin console. Once it has been reset, you will need to re-enroll MFA on your phone through Okta. After re-enrollment is complete, try connecting to the VPN again — the connection should succeed.

**Q: My VPN keeps disconnecting every 10-15 minutes, especially when I'm working from a hotel. How do I fix this?**
A: Hotel firewalls often block UDP traffic, which can cause frequent VPN disconnections. To resolve this, switch your VPN client from UDP to TCP by going to Preferences > Connection and changing the protocol to TCP. This should stabilize your connection on networks with restrictive firewalls.

**Q: My Teams video calls are pixelated and keep freezing, but the audio works fine. What can I do?**
A: This is commonly caused by a weak WiFi signal, especially if the issue started after changing desk locations. Check your WiFi signal strength — if it's low (one or two bars), the bandwidth may be insufficient for video. The best solution is to switch to a wired ethernet connection. You can use a USB-C dock with an ethernet port to connect directly to the network. A wired connection typically resolves video quality issues completely. If a wired connection isn't possible, try moving closer to a WiFi access point or request that IT assess wireless coverage in your area.

**Q: My VPN stopped working after I upgraded to a new phone and I'm getting a 'certificate not trusted' error. How do I fix this?**
A: This typically happens because your multi-factor authentication (MFA) was enrolled on your old device. To resolve this, you'll need to re-enroll MFA on your new phone. Contact your IT support team to reset your MFA enrollment in Okta. Once reset, you'll be provided a QR code to scan with your new phone's authenticator app. After completing the MFA re-enrollment, your VPN should connect successfully. Your IT team should also remove your old device from Okta to keep your account secure.

**Q: What VPN client does the company use?**
A: The company uses GlobalProtect VPN to provide secure remote access to internal systems.

**Q: What are the prerequisites for using the VPN?**
A: Before using the VPN, you need: 1) An active account in Okta, 2) MFA enrolled on your device, 3) A supported OS (Windows 10/11 or macOS 12+).

**Q: My VPN says 'Authentication failed' but my password is correct. What should I do?**
A: This is almost always MFA-related. Try the following steps: 1) Test your MFA token by logging into okta.company.com. 2) If MFA codes are rejected, check your phone's time sync: go to Settings > Date & Time > Set Automatically. 3) If you recently replaced your phone, your MFA enrolment needs to be reset — contact IT support to have your MFA factors reset in Okta Admin. 4) After reset, re-enrol by opening the Okta Verify app and scanning the QR code shown during enrolment.

**Q: Why does my VPN keep disconnecting every 10-20 minutes?**
A: This commonly happens on hotel or public WiFi networks that block UDP traffic on non-standard ports. To fix: 1) Open GlobalProtect settings > Preferences > Connection. 2) Change the protocol from UDP to TCP. 3) If the issue persists, try using your mobile hotspot instead to bypass the hotel/public network filtering.

**Q: How do I fix VPN disconnections when working from a hotel or coffee shop?**
A: Hotels and public WiFi networks frequently block UDP traffic on non-standard ports. Open GlobalProtect settings > Preferences > Connection and change the protocol from UDP to TCP. If that doesn't help, try using your mobile hotspot instead to bypass the network filtering.

**Q: I'm getting a 'Certificate not trusted' or 'Certificate validation failed' error on VPN. How do I fix it?**
A: This usually happens after a device replacement or OS reinstall. To fix: 1) Reinstall the GlobalProtect client from it.company.com/downloads. 2) If on macOS, ensure System Preferences > Security & Privacy > Full Disk Access includes GlobalProtect. 3) If the issue persists, you may also need to re-enrol MFA — contact IT support to reset your MFA factors in Okta Admin, then re-enrol via the Okta Verify app.

**Q: Where can I download the GlobalProtect VPN client?**
A: You can download the GlobalProtect VPN client from it.company.com/downloads.

**Q: My MFA codes are being rejected when I try to connect to the VPN. What should I do?**
A: Check your phone's time sync settings: go to Settings > Date & Time and ensure 'Set Automatically' is enabled. Incorrect time on your phone can cause MFA codes to be out of sync and get rejected.

**Q: I replaced my phone and now I can't connect to the VPN. What do I do?**
A: When you replace your phone, your MFA enrolment needs to be reset. Contact IT support to have your MFA factors reset in Okta Admin. Then re-enrol by opening the Okta Verify app on your new phone and scanning the QR code shown during the enrolment process.

**Q: How do I test if my MFA/Okta is working properly?**
A: You can test your MFA token by logging into okta.company.com. If the login works there, your MFA is functioning correctly and the VPN issue may be something else.

**Q: How do I change the VPN protocol from UDP to TCP in GlobalProtect?**
A: Open GlobalProtect settings > Preferences > Connection, and change the protocol from UDP to TCP.

**Q: What macOS permissions does GlobalProtect need?**
A: On macOS, GlobalProtect needs Full Disk Access. You can grant this by going to System Preferences > Security & Privacy > Full Disk Access and ensuring GlobalProtect is included.

**Q: What operating systems are supported for VPN access?**
A: The supported operating systems for VPN access are Windows 10, Windows 11, and macOS 12 or later.

**Q: How do I escalate a VPN issue that I can't resolve?**
A: If standard troubleshooting doesn't resolve the issue, raise it with the Network team via the #network-support Slack channel. Include: 1) A screenshot of the error message, 2) The output of the `gpdiag` command (run from the command line), 3) Whether the issue is consistent or intermittent.

**Q: I just reinstalled my OS and now VPN won't connect. What should I do?**
A: After an OS reinstall, you'll likely need to: 1) Reinstall the GlobalProtect client from it.company.com/downloads. 2) On macOS, grant Full Disk Access to GlobalProtect under System Preferences > Security & Privacy. 3) You may also need to re-enrol MFA — contact IT support to reset your MFA factors in Okta Admin, then re-enrol using the Okta Verify app.

**Q: What is the gpdiag command and when should I use it?**
A: The `gpdiag` command is a GlobalProtect diagnostic tool that you run from the command line. You should use it when escalating a VPN issue to the Network team — include its output along with a screenshot of the error and whether the issue is consistent or intermittent. Send this information to the #network-support Slack channel.

### Onboarding

**Q: How do I request a laptop setup for a new starter, including software access like GitHub and Figma?**
A: To set up a new starter's laptop, submit an onboarding request specifying the start date and required access. The IT team will image a laptop with the standard SOE build, create and add the user to the company GitHub organisation, and assign a Figma Pro licence from the available licence pool. The laptop will be delivered and ready for the user on their start date. Please submit requests in advance to ensure everything is prepared on time.

### Printing

**Q: My printer disappeared from my printer list after a Windows update and I can't find it on the network, but other people on my floor can still print. How do I fix this?**
A: This is likely caused by a Windows update removing your printer driver. To resolve this: 1) Open File Explorer and navigate to \\printserver\drivers\ to find the appropriate driver for your printer model (e.g., Canon-C3226). 2) Run the driver installer to reinstall it. 3) Once the driver is reinstalled, the printer should reappear in your printer list. 4) Print a test page to confirm it's working. If you don't have access to the print server path or are unsure which driver to install, contact IT support for assistance.

### Software

**Q: My large Excel file opens but shows a blank screen with no data visible. What's wrong?**
A: This is likely caused by legacy macros in the file being blocked by Excel's Protected View. To resolve this: 1) Save a copy of the file to your local drive. 2) Open the saved copy and click 'Enable Editing' in the yellow Protected View bar at the top of the screen. 3) If prompted, enable macros to allow the file content to load correctly. Note: Only enable macros on files from trusted sources, and be sure to follow your organization's macro security policy.

**Q: Adobe Creative Cloud is showing a licence expired warning and I can't open applications like Illustrator or Photoshop. How do I fix this?**
A: This is typically caused by a billing issue on the corporate Adobe account. Contact your IT support team so they can reach out to the Adobe account manager to apply a temporary licence extension (usually 7 days) to get you back up and running immediately. The Finance department will also need to be notified to resolve the underlying billing issue on the corporate account. This process usually takes about 30 minutes to restore access.

**Q: I'm trying to install Zoom but I'm getting a 'You don't have permission to install software' error. How can I get it installed?**
A: You don't have permission to install software directly on your machine, as software installs require IT approval. For immediate needs, contact IT and they can deploy Zoom to your computer remotely via Jamf Pro. For future software requests, use the Self Service app on your Mac to browse and install pre-approved applications without needing to contact IT.



---

*This knowledge base was generated by kb-forge from company IT support tickets and documentation.*
