# content-ops-desk

A small tool for the person who plans content across several sales platforms: Amazon, the webshop, marketplaces and a B2B shop. The question it answers every Monday is which listings must start this week, which are not ready to send, and whether the team has room for it all. I wrote it after reading how an e-commerce brand describes the job: planning and priorities, briefs and deadlines, quality control, project management in ClickUp, and standard procedures.

The data in `data/` is made up (five products, nine tasks).

    python -m cod.report data 2027-01-03
    python -m pytest

## What it does

- **Record check** (`cod/pim.py`). Checks one product record against one platform: title length, number of bullet points, images, translations and material. Limits differ by platform, so a title that is fine for the webshop can be wrong for Amazon.
- **Plan** (`cod/plan.py`). Each task type has a lead time (new listing 10 days, update 4, A+ content 14), which gives a "start by" date. It lists work that should already have begun. It also counts tasks in the week they must start, not the week they are due, because that is when the capacity is needed.
- **ClickUp file** (`cod/clickup.py`). Writes the open tasks as a CSV that ClickUp's importer can read, with the brief and the open problems in the description, and a high priority for a new listing that has problems.
- `docs/briefing_and_qc.md` is the one page brief, the check before sending, and what to do when a launch slips.

All limits are in `cod/rules.py`. They are working defaults and should be set from each platform's current style guide.

## Choices and limits

I count load by start week because a crunch that looks fine by due date is already a problem two weeks earlier. A task finished is left out of the count.

What it cannot do: it does not touch ClickUp or a PIM directly, it only writes the file for the importer. It does not judge whether a text is good, only whether it is complete, and the images are counted, not looked at. The platform limits are my defaults, not the real current ones.
