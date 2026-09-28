# Page status and publishing

A page's status tells you whether its content is currently public, remains a draft, or is waiting for a scheduled publication or expiry.

## Draft

A new page that has been saved but never published is a **Draft**.

Its content exists in the administration interface but is not yet available on the public website.

## Live

A page becomes **Live** when it is published.

The published version is the version available on the public website.

## Live + Draft

If you edit a page that is already Live and save those changes as a draft, Wagtail keeps the existing published version online.

The page is then **Live + Draft**:

- **Live** — the previously published version remains public.
- **Draft** — newer changes exist in Wagtail but have not yet been published.

Publishing the draft replaces the public version with the newer version.

## Expired

A previously Live page becomes **Expired** when a configured expiry date passes and Wagtail automatically unpublishes it.

## Previewing before publication

Use **Preview** to inspect a page before publishing your changes.

Previewing does not itself make the page public.

## Publishing

Use **Publish** when the current version is ready to become the public version.

Publishing runs the validation required by the page. If validation errors remain, Wagtail identifies them and the page cannot be successfully published until they are corrected.

The ability to publish depends on your permissions.

## Unpublishing

Unpublishing removes the currently Live page from the public website without deleting the page from Wagtail.

The page and its history therefore remain available in the administration interface.

Use **Delete** only when the page itself should be removed rather than merely taken offline.

## Scheduled publishing

Wagtail can schedule a page or a new revision to become Live at a future time.

Set **Go live at** to the required date and time and then select **Publish**.

Setting the date and merely saving the page as a draft does **not** schedule publication.

For an existing Live page, scheduling a new revision leaves the current public version online until the scheduled revision replaces it.

Only one revision of a page can be scheduled for publication at a time. Scheduling another revision replaces the previous publication schedule.

A scheduled revision can be identified and cancelled from the page's History.

## Scheduled unpublishing

Use **Expire at** to specify when a Live page should automatically be unpublished.

The expiry setting becomes effective when the revision containing it is published.

Be careful when publishing or scheduling later revisions of a page that already has an expiry date: the newer published revision can replace or remove the existing expiry setting.

## Permissions

The publication controls available to you depend on your permissions for the relevant part of the Fommes page tree.

Being able to edit a page does not necessarily mean that you can publish it.
