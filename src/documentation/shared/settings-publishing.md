# Settings & publishing

Every Fommes page has a **Settings** tab. Its core is Wagtail's standard publishing/scheduling and
comment controls; see **Page status and publishing** (Item 1) for how Draft / Live / Live+Draft / Expired
states work, and how Go live at / Expire at scheduling behaves.

## What's on the Settings tab
- **Scheduled publishing** (Go live at / Expire at) — opened via the Status side panel; see Item 1.
- **Comments** — comment notifications for the page.
- **Show in menus** — include this page in automatically generated site menus.
- **Is nav group** — see below.

## Is nav group
When enabled, the page does not display its own content — visitors are redirected to its first live child.
Only enable this when the page is meant to act as a navigation grouping node. Do not build substantive
page content on a page being used this way.

This combination (scheduling, comments, Show in menus, Is nav group) is confirmed on `SectionLandingPage`
and, per the cross-page inventory, matches on 21 of 22 page types. **Article is the confirmed exception**:
its Settings tab replaces the navigation fields with **Post date** instead. A Page Guide should link here
by default, and only expand inline where a page's Settings tab genuinely differs (as Article's does) or
where a control's consequence isn't obvious (as with Is nav group).
