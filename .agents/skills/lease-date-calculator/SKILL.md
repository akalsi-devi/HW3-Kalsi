---
name: lease-date-calculator
description: Computes key lease dates for commercial real estate leases. Given a lease start date and term length, calculates the expiration date, critical milestone dates (notice windows, renewal deadlines), business days until expiration, and current lease status. Use when the user asks about lease expiration, renewal deadlines, notice periods, or how much time is left on a lease.
---

## When to use this skill
Use this skill when the user provides a lease start date and term length and wants to know:
- When the lease expires
- When notice must be given (e.g. 6 or 12 months before expiration)
- When renewal options must be exercised
- How many business days remain until expiration
- Whether the lease is active, expiring soon, or already expired

## When NOT to use this skill
- Do not use this skill for residential leases with different notice rules
- Do not use this skill if no start date or term length is provided
- Do not attempt to calculate rent escalations, CAM charges, or financial terms
- Do not provide legal advice about lease obligations

## Expected Inputs
- Lease start date (format: YYYY-MM-DD or MM/DD/YYYY)
- Lease term length in months or years
- Optional: notice period in months (default: 6)
- Optional: renewal option period in months (default: 3)

## Step-by-Step Instructions
1. Parse the lease start date and term length from the user input
2. Run scripts/lease_dates.py with the parsed inputs
3. Read the output and present it clearly to the user
4. Highlight any dates that are within 90 days of today in bold
5. If the lease is already expired, flag it clearly for human review

## Expected Output Format
Present the results in this format:

**Lease Summary**
- Start Date: [date]
- End Date: [date]
- Lease Status: [Active / Expiring Soon / Expired]
- Business Days Remaining: [number]

**Key Milestone Dates**
- Notice Deadline: [date] — must give notice by this date
- Renewal Option Deadline: [date] — must exercise renewal by this date

**Flags for Human Review**
- Note anything expiring within 90 days or already expired

## Limitations
- Business day calculations exclude US feder