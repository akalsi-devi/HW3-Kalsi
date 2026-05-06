#!/usr/bin/env python3
import argparse
from datetime import date, timedelta, datetime
from dateutil.relativedelta import relativedelta
import sys

def is_business_day(d):
    if d.weekday() >= 5:
        return False
    federal_holidays = [(1,1),(7,4),(11,11),(12,25)]
    if (d.month, d.day) in federal_holidays:
        return False
    return True

def count_business_days(start, end):
    if end <= start:
        return 0
    count = 0
    current = start
    while current < end:
        if is_business_day(current):
            count += 1
        current += timedelta(days=1)
    return count

def parse_date(date_str):
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m-%d-%Y"):
        try:
            return datetime.strptime(date_str, fmt).date()
        except ValueError:
            continue
    print(f"Error: Could not parse date '{date_str}'.")
    sys.exit(1)

def get_lease_status(today, end_date):
    days_remaining = (end_date - today).days
    if days_remaining < 0:
        return "EXPIRED"
    elif days_remaining <= 90:
        return "EXPIRING SOON"
    else:
        return "Active"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", required=True)
    parser.add_argument("--term", required=True, type=int)
    parser.add_argument("--notice", type=int, default=6)
    parser.add_argument("--renewal", type=int, default=3)
    args = parser.parse_args()

    start_date = parse_date(args.start)
    end_date = start_date + relativedelta(months=args.term)
    notice_deadline = end_date - relativedelta(months=args.notice)
    renewal_deadline = end_date - relativedelta(months=args.renewal)
    today = date.today()
    business_days = count_business_days(today, end_date)
    status = get_lease_status(today, end_date)

    print("=" * 50)
    print("LEASE DATE SUMMARY")
    print("=" * 50)
    print(f"Start Date:               {start_date.strftime('%B %d, %Y')}")
    print(f"End Date:                 {end_date.strftime('%B %d, %Y')}")
    print(f"Lease Status:             {status}")
    print(f"Business Days Remaining:  {business_days}")
    print()
    print("KEY MILESTONE DATES")
    print("-" * 50)
    print(f"Notice Deadline:          {notice_deadline.strftime('%B %d, %Y')}")
    print(f"Renewal Option Deadline:  {renewal_deadline.strftime('%B %d, %Y')}")
    print()

    flags = []
    if status == "EXPIRED":
        flags.append("WARNING: This lease has already expired.")
    if status == "EXPIRING SOON":
        flags.append("WARNING: Lease expires within 90 days.")
    if today >= notice_deadline:
        flags.append("WARNING: Notice deadline has already passed.")
    if today >= renewal_deadline:
        flags.append("WARNING: Renewal option deadline has already passed.")

    if flags:
        print("FLAGS FOR HUMAN REVIEW")
        print("-" * 50)
        for flag in flags:
            print(f"* {flag}")
    else:
        print("No immediate flags.")
    print("=" * 50)

if __name__ == "__main__":
    main()
