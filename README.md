# HW3: lease-date-calculator Skill

## What the skill does
Computes key lease dates for commercial real estate leases. Given a 
lease start date and term length, it calculates the expiration date, 
critical milestone dates (notice deadlines, renewal option deadlines), 
business days until expiration, and current lease status.

## Why I chose it
As a Senior Administrator in Asset Services at Cushman & Wakefield, 
lease date tracking is a core part of my daily work. Missing a notice 
deadline or renewal window can have serious consequences for a property. 
This skill automates the deterministic part of that calculation so 
nothing gets missed.

## How to use it
Install the dependency:
    pip3 install python-dateutil

Run the script:
    python3 .agents/skills/lease-date-calculator/scripts/lease_dates.py \
      --start 2025-01-01 \
      --term 60 \
      --notice 6 \
      --renewal 3

Arguments:
- --start: Lease start date (YYYY-MM-DD or MM/DD/YYYY)
- --term: Lease term in months
- --notice: Notice period in months (default: 6)
- --renewal: Renewal option window in months (default: 3)

## What the script does
lease_dates.py handles all deterministic calculations:
- Parses flexible date formats
- Computes expiration date using exact calendar math
- Calculates notice and renewal deadlines
- Counts business days remaining (excluding weekends and US federal holidays)
- Determines lease status (Active, Expiring Soon, Expired)
- Flags any deadlines that have already passed

A language model cannot do this reliably on its own because date math, 
business day counting, and status logic require deterministic computation.

## What worked well
- The script handles multiple date formats automatically
- The FLAGS FOR HUMAN REVIEW section makes it clear when action is needed
- The skill is narrow enough to be genuinely reusable

## Limitations
- Federal holiday list is simplified (major holidays only)
- Does not account for jurisdiction-specific notice rules
- Does not handle rent escalations or financial lease terms
- Always recommend human review before acting on any lease date output

## Video Walkthrough
https://youtu.be/b74pNDwP4j0