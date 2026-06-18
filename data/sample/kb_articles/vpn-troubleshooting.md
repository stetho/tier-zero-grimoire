# VPN Troubleshooting Guide

**Category:** Network Access  
**Last Updated:** 2024-01-15  
**Author:** IT Support Team  

## Overview

The company uses GlobalProtect VPN to provide secure remote access to internal systems. This article covers the most common VPN issues and their resolutions.

## Prerequisites

Before troubleshooting, confirm:
- User has an active account in Okta
- MFA is enrolled on the user's device
- User is running a supported OS (Windows 10/11 or macOS 12+)

## Common Issues

### Cannot Connect - Authentication Failed

This is the most common VPN issue and is almost always MFA-related.

**Symptoms:** VPN client shows "Authentication failed" or "Invalid credentials" despite correct password.

**Resolution:**
1. Check if the user's MFA token is working by testing Okta login at okta.company.com
2. If MFA codes are rejected, check phone time sync: Settings > Date & Time > Set Automatically
3. If phone was recently replaced, the MFA enrolment needs to be reset — log into Okta Admin, find the user, and reset their MFA factors
4. User should re-enrol by opening the Okta Verify app and scanning the QR code shown during enrolment

### VPN Connects but Drops Frequently

**Symptoms:** VPN connects successfully but disconnects every 10–20 minutes, particularly when working from hotels or coffee shops.

**Resolution:**
1. Open GlobalProtect settings > Preferences > Connection
2. Change protocol from UDP to TCP
3. Hotels and public WiFi networks frequently block UDP traffic on non-standard ports
4. If issue persists, try using the mobile hotspot instead to bypass hotel network filtering

### Certificate Not Trusted Error

**Symptoms:** "Certificate not trusted" or "Certificate validation failed" error on first connection attempt.

**Resolution:**
1. This usually follows a device replacement or OS reinstall
2. Reinstall the GlobalProtect client from it.company.com/downloads
3. If on macOS, ensure System Preferences > Security & Privacy > Full Disk Access includes GlobalProtect
4. If issue persists, MFA re-enrolment is likely also required (see Authentication Failed above)

## Escalation

If none of the above resolve the issue, raise with the Network team via the #network-support Slack channel, including:
- Screenshot of the error message
- Output of `gpdiag` (run from command line)
- Whether the issue is consistent or intermittent
