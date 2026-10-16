## Users and roles

Unit: `users_permissions`

### Upstream: how-to-guides/manage-users-and-roles/markdown

# Manage users and roles

Page URL: https://guide.wagtail.org/en/how-to-guides/manage-users-and-roles/

> As an administrator, a common task will be adding, modifying or removing user profiles.

Wagtail allows several users to manage content in the admin interface. These users have roles, which determine the access rights they can exercise.

Note: The user roles in your [Admin interface](/en/concepts/wagtail-interfaces/) may be different from these because Wagtail is highly customizable. If this is the case, contact your web developer for more details.

By default, there are three user roles:

## Administrator

An administrator has the highest level of access to the admin interface, and are able to perform all actions in the [Admin interface](/en/concepts/wagtail-interfaces/). A common task of an administrator is to add, modify, or remove user profiles. As an administrator, you can add, modify, and remove users via the Users interface. To access the Users interface, go to **Settings > Users** from the Wagtail [Sidebar](/en/how-to-guides/find-your-way-around/).

In the [Users interface](/en/concepts/wagtail-interfaces/), you can see all of your users, their usernames, roles, and status. The status of a user can either be active or inactive. You can sort this listing either by Name or Username.

![The users listing with search and a CTA to add users This shows three rows with users Olivia Ava Admin User and Muddy Waters](https://guide-media.wagtail.org/images/The_users_listing_with_search_and_a_CTA_to_add.width-900_HrsMly9.png)

Select multiple users by checking the checkbox to the left of each user row, then use the bulk action bar at the bottom to perform an action on all selected users.

![The users listing with checkboxes in the first column The checkbox for the Admin user row has been checked and a footer with different actions shows at the bottom of the screen](https://guide-media.wagtail.org/images/The_users_listing_with_checkboxes_in_the_first.width-900_j4UH2pO.png)

Clicking on a user’s name opens their profile in an [edit screen.](/en/concepts/wagtail-interfaces/) From here, you can then edit that user's details. It is also possible to change users’ passwords from their edit screen, but it is worth encouraging your users to use the **Forgotten password** link on the login screen instead. This should save you some time!

## Moderator

A moderator has the next level of access after an administrator. A moderator has access to creating drafts and publishing them. However, a moderator can't access the [Settings](/en/how-to-guides/find-your-way-around/) section of the [Admin interface](/en/concepts/wagtail-interfaces/).

## Editor

An editor has the least level of access to the [Admin interface](/en/concepts/wagtail-interfaces/). An editor can only create drafts but not publish them. Also, as in the case of a moderator, an editor can't access the [Settings](/en/how-to-guides/find-your-way-around/) section of the [Admin interface](/en/concepts/wagtail-interfaces/).

### Upstream: concepts/users-status/markdown

# Users status

Page URL: https://guide.wagtail.org/en/concepts/users-status/

> A Wagtail user can either be active or inactive. A user is active if they have the right permissions to log in and perform any action in the Admin interface.

A Wagtail user can either be active or inactive. A user is active if they have the right permissions to log in and perform any action in the [Admin interface](/en/concepts/wagtail-interfaces/).

The status of a user determines whether that user still has the right permission to perform any action in the Admin interface. Wagtail provides for two statuses: active and inactive.

## Active status

A user is active if they have the right permission to log into the [Admin interface](/en/concepts/wagtail-interfaces/) and perform an action. This action could be as simple as making a draft.

## Inactive status

When a user loses access to the [Admin interface](/en/concepts/), they become inactive. Changing the status of a user from active to inactive is one of the rights reserved exclusively to an Administrator.

Making a user inactive is an alternative to deleting the user. This is because if you delete a user, you lose all the records or history of all actions that such a user has performed in the past. This might lead to some inconvenience. By making such users inactive instead, you deny them their access to the [Admin interface](/en/concepts/wagtail-interfaces/) while preserving the records of their actions while they were active.

