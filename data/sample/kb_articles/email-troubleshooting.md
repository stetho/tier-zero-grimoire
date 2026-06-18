# Email Troubleshooting & Management

**Category:** Email  
**Last Updated:** 2024-01-18  
**Author:** IT Support Team  

## Overview

The company uses Microsoft 365 (Exchange Online) for email. This article covers common Outlook issues, email delivery problems, and mailbox management.

## Outlook Issues

### Outlook Stuck on Loading / Not Showing Emails

If Outlook loads but shows no emails, or hangs on the loading screen:

1. **Clear the OST cache** (this is the most effective fix):
   - Close Outlook completely
   - Open File Explorer and navigate to: `%localappdata%\Microsoft\Outlook`
   - Find the .ost file (usually named after your email address)
   - Rename it to `.ost.old` (do not delete — keeps a backup)
   - Reopen Outlook — it will rebuild the cache from the server (takes 5–30 minutes depending on mailbox size)

2. If rebuilding cache doesn't help, run the Office repair tool: Control Panel > Programs > Microsoft 365 > Change > Quick Repair

### Shared Mailbox Not Appearing

If a shared mailbox has been granted but doesn't appear in Outlook:
1. Close and reopen Outlook — auto-mapping can take up to an hour
2. If still missing after an hour, add manually:
   - File > Account Settings > Account Settings
   - Double-click the Exchange account > More Settings > Advanced > Add
   - Type the shared mailbox email address
3. If the mailbox still doesn't appear, verify the permission has actually been applied in Exchange Admin Center

## Email Delivery Issues

### Attachment Size Limits

Exchange Online enforces a **25MB maximum attachment size**. This applies to both sending and receiving.

For files larger than 25MB:
- Upload to SharePoint or OneDrive and share the link instead
- In Outlook: Insert > Attach File > Browse > when you select the file, Outlook 365 will offer to upload to OneDrive automatically
- For very large files (>1GB), use the company's managed file transfer service at transfer.company.com

### Emails Going to Recipient's Spam

If recipients report your emails are landing in their spam:
1. Check your email signature — ensure you're sending from your primary @company.com address, not a subdomain
2. If the issue is persistent and widespread, escalate to IT — it may indicate an SPF/DKIM/DMARC misconfiguration on a sending subdomain
3. Ask the recipient to add your email address to their contacts as a short-term workaround

### Emails Bouncing Back

Common bounce reasons:
- **"Message too large"** — see attachment limits above
- **"Recipient not found"** — double-check email address spelling; if external, the recipient's mail server may be blocking inbound mail
- **"5.7.1 Unable to relay"** — escalate to IT, this indicates a relay configuration issue

## Mailbox Management

### Recovering Deleted Emails

Deleted emails are retained for **30 days** in the recoverable items folder.

Users can self-recover from the Deleted Items folder or by right-clicking in Outlook > "Recover Deleted Items".

If the email has been hard-deleted or the 30 days have passed:
- IT can attempt recovery via Microsoft 365 eDiscovery for up to 30 days post-deletion
- After 30 days, recovery is not possible — this is a firm limit
- For urgent recoveries, contact IT immediately — time matters

### Mailbox Size

The standard mailbox quota is **100GB**. If you receive a warning:
1. Archive old emails: File > Cleanup Tools > Archive (moves to local .pst or Online Archive)
2. Empty Deleted Items and Junk folders
3. Large attachments are a common cause — search for emails with attachments over 5MB and consider deleting after saving the attachment elsewhere

## Shared and Resource Mailboxes

Shared mailboxes (e.g., support@company.com) and room/resource mailboxes are managed by IT.

To request:
- **New shared mailbox:** submit a request with the desired email address, display name, and list of members who need access
- **Room booking calendar:** submit a request with room name, capacity, and booking policy preferences
- **Distribution list:** submit with list name and initial members; members can be added/removed via Outlook (if owner) or by IT request
