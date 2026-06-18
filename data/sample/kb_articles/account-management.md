# Account Management & MFA

**Category:** Account Management  
**Last Updated:** 2024-01-10  
**Author:** IT Support Team  

## Overview

This article covers password resets, account unlocks, and MFA (Multi-Factor Authentication) management. All company systems use Okta as the identity provider.

## Self-Service Options (User Can Do These)

### Password Reset
Users can reset their own password without contacting IT:
1. Go to password.company.com
2. Enter your company email address
3. Follow the reset link sent to your personal email (registered during onboarding)

**Note:** This requires MFA to be working. If MFA is also broken, the user must contact IT.

### Account Unlock
After 10 failed login attempts, accounts are automatically locked for 30 minutes. Users can:
- Wait 30 minutes for automatic unlock, or
- Use the self-service unlock at password.company.com

## IT-Assisted Processes

### Password Reset (IT-Assisted)
When a user is fully locked out and self-service isn't available:
1. Verify identity — ask security question or verify via line manager
2. Open Okta Admin > Directory > People > find user
3. Click "Reset Password" and choose "Send email" or "Temporary password"
4. Set a temporary password and force change on next login

### MFA Reset
Required when user gets a new device or loses access to their authenticator app:

**Identity verification is mandatory before resetting MFA.** Use one of:
- Video call with line manager present
- In-person verification at IT desk

Once identity is confirmed:
1. Okta Admin > Directory > People > find user
2. Click "More Actions" > "Reset Multifactor"
3. All enrolled factors are cleared
4. User must re-enrol at next login — they'll be prompted automatically
5. Advise user to save their recovery codes this time (shown during enrolment)

## MFA Troubleshooting

### Codes Being Rejected
TOTP codes (the 6-digit codes) are time-sensitive — they expire every 30 seconds.

If valid-looking codes are being rejected:
1. Check phone time is set to automatic: Settings > Date & Time > Set Automatically
2. Even a 2-minute drift will cause all codes to fail
3. After fixing time sync, existing codes will work immediately — no re-enrolment needed

### Lost Authenticator App Access
If a user cannot access their authenticator app at all (broken phone, lost device):
1. Check if they have recovery codes saved (given during initial enrolment)
2. If yes, they can use a recovery code to log in and re-enrol a new device
3. If no recovery codes, follow the MFA Reset process above

## Important Notes

- Never reset MFA without verifying identity — this is a social engineering attack vector
- Recovery codes should be stored in a password manager, not in email
- Users on the IT team require dual approval for MFA resets as a security control
