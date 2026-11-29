# Worked example: missed appointments

**Status:** illustrative walkthrough written for the package. No clinic trial,
human assessment, measured effect, or measured runtime is claimed.

## Problem

Reduce missed appointments without replacing booking software or collecting more
personal data. A four-week pilot must fit existing staff capacity.

## Candidate mechanism

Manufacturing pull systems replenish capacity only when demand is confirmed.
A clinic could invite patients to reconfirm selected slots, then offer voluntarily
released appointments to an existing opt-in waiting list.

| Source relationship | Proposed clinic relationship |
|---|---|
| Work proceeds when downstream capacity is available | A released slot triggers one waitlist offer |
| A small work-in-progress limit prevents overload | Cap simultaneous offers to available appointments |
| Visible state prevents duplicate work | Record offered, accepted, and expired states |

## Where the analogy breaks

Patients cannot be treated as interchangeable inventory. Nonresponse does not
mean a patient no longer needs care. Accessibility, urgency, and staff judgment
must override an automated queue. Unconfirmed bookings must not be cancelled
without an appropriate clinic policy.

## Small experiment

Use the clinic's existing waiting list and communication process. Compare filled
released slots, staff minutes, complaints, and missed appointments against an
appropriate historical or concurrent comparison. Predeclare eligibility and
success criteria with clinic staff before the pilot.

The mechanism is a proposal, not a new invention: appointment reminders and
waitlists are established practices. Search relevant health-services research
before choosing a specific intervention. Do not assign a precise effect estimate
without data.

## Effort

A quick pass explores one problem path. A full pass expands three paths and adds
prior-work searches and revisions. Neither runtime nor token cost has been
measured for this example; record both in the host when running it.
