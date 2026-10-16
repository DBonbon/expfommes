# Page actions

Wagtail provides actions for managing an existing page in addition to editing its content.

The actions available depend on the page and your permissions. They can be accessed from the page's **Actions** menu or from its listing in the Explorer.

## Copy a page

Use **Copy** when you want to create a new page based on an existing one rather than starting from an empty page.

Select **Copy** for the existing page.

Wagtail then allows you to specify information for the new page, including:

- its title;
- its slug;
- its parent page;
- whether the copy should be published immediately, where permitted.

Confirm with **Copy this page**.

The result is a new page based on the original.

Before using a copied page, review its content and settings to make sure information inherited from the original is appropriate for the new page.

## Move a page

Use **Move** when an existing page needs to be placed under a different parent in the page tree.

Moving changes the page's position in the tree; it does not create another copy of the page.

The available destination and whether you can perform the move depend on the Fommes page structure and your permissions.

## Delete a page

Use **Delete** when the page itself should be removed.

Do not use Delete merely because content should no longer be public. If the page should remain in Fommes but disappear from the public website, use **Unpublish** instead.

Before confirming deletion, check that you are acting on the intended page and consider its position in the page tree.

## Reorder child pages

Where ordering is available, Wagtail allows child pages under the same parent to be reordered.

Use this when the order of pages within that parent needs to change without moving them to another part of the tree.

## Permissions and structural restrictions

Not every action is available for every page.

Fommes combines:

- your Wagtail permissions; and
- the structural rules governing which page types can exist beneath which parents.

If an action or destination is unavailable, do not assume that the page should be recreated elsewhere. Check the relevant Page Type Guide and your permissions first.
