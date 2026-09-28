# Selected Wagtail Editor Guide Sources

## Getting started with Wagtail

Unit: `getting_started`

### Upstream: getting-started/markdown

# Getting started

Page URL: https://guide.wagtail.org/en/getting-started/

> Here are our step-by-step tutorials to learn Wagtail concepts.

Here are our step-by-step tutorials to learn Wagtail concepts.

### Upstream: getting-started/overview/markdown

# Overview

Page URL: https://guide.wagtail.org/en/getting-started/overview/

> If you're brand new to Wagtail, we recommend you go through our guides in sequence. Otherwise, you can click through the different categories below to learn more about different aspects of Wagtail.

Welcome to the Wagtail User Guide!

If you’re here, you probably already know that Wagtail is an open-source Content Management System (CMS) created by Torchbox and supported by an international core team of developers. Wagtail is a popular CMS for many websites because it's scalable and highly customizable.

This guide is a collection of tutorials, how-to guides, reference guides, and explanations of concepts that help you learn how to manage content on a standard Wagtail website. If you’re an editor, administrator, or general user of Wagtail, this guide is for you. If you’re a developer, you might find the [developer documentation](https://docs.wagtail.org/) more useful.

If you're totally new to Wagtail, it is best that you read through this User Guide in sequence. Otherwise, you can click through the different categories in this User Guide to learn more about the different aspects of the Wagtail [Admin interface](/en/concepts/wagtail-interfaces/).

## The Wagtail demo site

The examples in this guide use the [bakerydemo demo website](https://github.com/wagtail/bakerydemo) as a sample website. However, the instructions are general enough to be applicable to any Wagtail website.

This documentation uses the URL [www.example.com](https://www.example.com/) to represent the root or homepage of your website.

## Log in to the admin interface

Editors start by logging into the [Admin interface](/en/concepts/wagtail-interfaces/). You can access the login page, by appending ***/admin*** to the end of your root URL. For example, ***www.example.com/admin***. On the login page, enter your username and password and click **Sign in**.

![Screenshot of "Sign in to Wagtail" screen, with username, password, "Remember me" fields, a "Forgotten password?" link, and a submit button. Shows the Wagtail logo at the bottom, and has a gradient background from teal to indigo](https://guide-media.wagtail.org/images/Screenshot_of_22Sign_in_to_Wagtail22_screen_wi.width-900_zfnbcw5.png)

## Finding your way around

Unit: `navigation`

### Upstream: how-to-guides/find-your-way-around/markdown

# Find your way around

Page URL: https://guide.wagtail.org/en/how-to-guides/find-your-way-around/

> This section describes the different pages that you will see as you navigate around the CMS, and how you can find the content that you are looking for.

This section describes the different pages that you are going to see as you navigate around the Wagtail [Admin interface](/en/concepts/wagtail-interfaces/).

## The Dashboard

The **Dashboard** is the main hub of the Wagtail website. From the dashboard, you can access all of the content you create in Wagtail as well as reports, settings, and other content management features.

If you access a new version of Wagtail for the first time, your **Dashboard** shows a banner notifying you of the changes to Wagtail. The banner has a link to the User guide, where you can learn more about these changes.

![Wagtail dashboard with new Things in Wagtail 4 have changed banner](https://guide-media.wagtail.org/images/Wagtail_dashboard_with_new_Things_in_Wagtail_4.width-900_RFwEK1H.png)

Note: What you see in your **Dashboard** depends on your user role. Common user roles include editors, moderators, and administrators.

Wagtail is highly customizable, so your **Dashboard** may look different from the one in this demonstration. This User guide uses the Wagtail Bakery for demonstration purposes. If you have trouble locating a panel or feature, you may want to ask your webmaster or developer if they added any customizations.

### How to reach the Dashboard

Logging into Wagtail automatically takes you to the **Dashboard**. If you navigate away from the dashboard, you can return to it at any time by clicking on the Wagtail logo in the top-left section of your screen.

The following are some of the tools that you can find within the **Dashboard**:

### The Dashboard panels

The dashboard panels provide you with an overview of the various states of your Wagtail pages.

### The dashboard panels

![Screenshot of Wagtails dashboard with sidebar header summary metrics and listing for pages in different states](https://guide-media.wagtail.org/images/Screenshot_of_Wagtails_dashboard_with_sidebar_.width-900_QlyJUwJ.png)

The different panels on your dashboard are as follows:

#### Your pages in a workflow

The *Your pages in a workflow* panel shows you any pages in moderation that you own or have submitted for moderation yourself. It also shows the moderation tasks that are pending and how long the tasks have been open.

#### Awaiting your review

If your webmaster or web developer gives you permission to perform moderation actions, your Wagtail dashboard displays the *Awaiting your review* panel. This panel shows content that's ready for you to review.

From the panel, you can perform the following actions:

- Click the name of a page to edit that page.
- Use the buttons to move the page to the next stage in your workflow by requesting changes to a page, approving the page, or approving the page with a comment.
- Get a quick view of the page status by hovering over the indicator circles to get more information about the pending task. The indicator circles show a tick for a completed task or an empty circle for an incomplete one.
- See how long a page has been waiting for review.

#### Your most recent edits

The *Your most recent edits* panel displays the five pages you last edited.

The panel also shows the date that you last edited the pages as well as the [current status of the page](/en/reference/page-status-definitions/)s.

#### Your locked pages

The *Your locked pages* panel shows all of the pages you've locked so that only you can edit them. From this panel, you can quickly view the date you locked a page. To edit a locked page, click the name.

### The Sidebar

On the left-hand side of the dashboard and throughout Wagtail is a menu called the **Sidebar**. You can use the **Sidebar** to navigate to different parts of Wagtail.

The **Sidebar** helps you quickly access your content as well as Wagtail features and settings. The items on the **Sidebar** can vary depending on what your developer or webmaster decides to give you access to. A standard Wagtail installation has the main Wagtail features in the sidebar. These features include Search, Documents, Snippets, Forms, Reports, Settings, and Help.

Note: If you want the **Sidebar** to take up less space, you can click the white arrow near the top of the **Sidebar** to switch it into *slim* mode and give yourself more space for writing.

### The Explorer page

The Explorer page allows you to view a page’s children and perform actions on them. On the Explorer page, you can publish and unpublish pages. You can also move the pages to other sections, drill down into the content tree, or reorder child pages within a parent.

You can see the name of the page whose Explorer page you are on as a heading at the top of the screen. If the page has child pages within it, then you can see a list displaying the child pages below the heading. Clicking the title of a child page takes you to the edit screen, from which you can edit that child page.

If you hover over a child page, you get an arrow on the right-hand side of that child page row. Clicking the arrow displays a further level of child pages.

![Listing of pages with highlight on the arrow of a child page Blog when hovered over](https://guide-media.wagtail.org/images/Listing_of_pages_with_highlight_on_the_arrow_o.width-900_uCnVcoL.png)

Additionally, hovering over a child page displays a checkbox at the left-hand side of the child page row. Selecting one or more child pages by clicking their checkboxes gives you an action bar at the bottom of the Explorer page. Clicking on any of the options in the action bar takes you to a confirmation page from which you can confirm the action.

![The page listing with checkboxes in the first column two of which are checked At the bottom is an actions menu with different buttons and a 2 pages selected label](https://guide-media.wagtail.org/images/The_page_listing_with_checkboxes_in_the_first_.width-900_XMD8r5A.png)

As you drill down through the site, the breadcrumb (the row of pages beginning with the home icon) displays the path you have taken. Clicking on the page titles in the breadcrumb takes you to the Explorer screen for that page.

![Close-up of the pages breadcrumb with icon buttons next to it The breadcrumb reads Root  Welcome to the Wagtail bakery  Breads](https://guide-media.wagtail.org/images/Close-up_of_the_pages_breadcrumb_with_icon_but.width-900_ajJ67se.png)

Clicking on the **… Actions** dropdown shows a list of actions for the parent page, like Move, Copy, Delete, Unpublish, and History. Also, clicking the Sort menu order option from the dropdown takes you to the ordering page.

![Breads page listing with expanded three dots Actions menu in the header showing 7 different page actions One Add child page is highlighted in red](https://guide-media.wagtail.org/images/Breads_page_listing_with_expanded_three_dots_A.width-900_9Cddamn.png)

To view the parent page on the live website, click **Live** from the top-right side of the Explorer page.

### Search Wagtail

The search feature is the topmost feature in the Wagtail **Sidebar**. You can use the search feature to quickly search for content in Wagtail.

![Search screen with bread typed in focused field and There are 6 matching pages underneath The results show filters and sorting options and four results rows are visible underneath](https://guide-media.wagtail.org/images/Search_screen_with_bread_typed_in_focused_fiel.width-900_c6bO1hD.png)

### Adjust Wagtail's settings

Click **Settings** from the Wagtail sidebar to access Wagtail settings. If you have the correct role, you'll be able to add users, add user groups, and perform other administrative tasks.

### Get help

Click **Help** from the Wagtail sidebar to access links to the user documentation and the new features of the latest version of Wagtail.

### Upstream: concepts/wagtail-interfaces/markdown

# Wagtail interfaces

Page URL: https://guide.wagtail.org/en/concepts/wagtail-interfaces/

> A Wagtail interface is a screen in the Wagtail portal where you can manage a particular content type. The following are the several interfaces available to you in the Wagtail CMS.

A Wagtail interface is a screen in the Wagtail portal where you can manage a particular content type. The following are the several interfaces available to you in the Wagtail CMS:

## Admin interface

The admin interface is the official name for the entire Wagtail content management portal, from which you can manage your content. It represents the entire part of Wagtail from which you can add content such as text, images, documents, and snippets. You can also perform other non-code operations, whether you are an editor, moderator, or administrator of a Wagtail website.

## Image interface

The Image interface refers to the screen you get when you click **Images** from the [Sidebar](/en/how-to-guides/find-your-way-around/). You can [manage images](/en/how-to-guides/manage-images/) from this interface: add images, add tags to images, or modify the data associated with an existing image record from this interface. Also, you can sort the existing images either alphabetically, by their upload dates, or by their file size.

## Documents interface

The Document interface refers to the screen you get when you click **Documents** from the [Sidebar](/en/how-to-guides/find-your-way-around/). This interface allows you to [manage documents](/en/how-to-guides/manage-documents/) from the Admin interface. On this interface, you can filter existing documents by their collection and perform bulk actions on them by clicking the checkboxes located at the left-hand side of each document.

## Snippets interface

Another interface Wagtail provides is the Snippets interface. The Snippets interface allows you to [manage snippets](/en/how-to-guides/manage-snippets/) on your Wagtail websites.

Snippets are reusable components that you can use in multiple places on your Wagtail website. To access the Snippets interface, click Snippets from the [Sidebar](/en/how-to-guides/find-your-way-around/). To learn how to manage snippets, go to the [Manage snippets](/en/how-to-guides/manage-snippets/) section of this User guide documentation.

## Collections interface

The Collections interface refers to the screen from which you can [manage your collections](/en/how-to-guides/manage-collections/). It's important to understand what collections are and their uses. Collections allow you to control access to specific sets of images and documents. Another way of using collections is by using it to group related images or documents.

## Redirects interface

The Redirects interface refers to the screen from which you can [configure your redirects](/en/how-to-guides/manage-redirects/). For proper context, a redirect helps send visitors and search engines to a new page if your web page becomes unavailable (404). This way, visitors won’t end up on a broken journey that results in a *page not found*.

## Users interface

Wagtail allows you to give multiple users the right to manage the content of your website via the [Admin interface](/en/concepts/wagtail-interfaces/). These users can perform actions simultaneously in your [Admin interface](/en/concepts/wagtail-interfaces/) and the kind of action they can perform depends on the roles assigned to them.

The Users interface is the screen from which you can [manage these users](/en/how-to-guides/manage-users-and-roles/). In the Users interface, you can see a list of all of your users, their usernames, roles, and status. It's also possible to sort this listing either by Name or Username.

## Workflow interface

The Workflow interface is the screen from which you set up your workflows. On this interface, you can add new workflows and access the edit screen, from which you can edit the existing ones.

To learn about Workflows and how to set them up, go to [Configure workflows for the moderation](/en/how-to-guides/configure-workflows-for-moderation/) guide of this User guide documentation.

## Tasks interface

The Workflow interface is the screen from which you set and manage your Workflow tasks. On this interface, you can add new tasks and access the edit screen, from which you can edit the existing ones.

To learn about Workflow tasks and how to set them up, go to [Configure workflows for the moderation](/en/how-to-guides/configure-workflows-for-moderation/) guide of this User guide documentation.

## Edit screen

An edit screen is any screen in the admin interface, from which you can edit your pages, snippets, images, documents, and other items related to the management of your content.

## Working with pages

Unit: `pages`

### Upstream: concepts/pages/markdown

# Pages

Page URL: https://guide.wagtail.org/en/concepts/pages/

> You can use Wagtail Pages to organize the content of your Wagtail websites. It's common for a typical website to have multiple web pages, and the web pages themselves can have several sections. The same is true for Wagtail pages.

You can use Wagtail Pages to organize the content of your website. It's common for a typical website to have multiple web pages, organized in several sections. The same is true in the CMS. Wagtail pages can have child pages within them. In turn, these child pages can have child pages of their own. You can use this **page tree structure** to represent the sections of the site.

## Wagtail page tree structure

The structure of a Wagtail website is like a tree. At the top of this tree-like structure is a *Root page* which branches off to several child pages. This is meant to match the information architecture of the website; with the homepage at the top, then "level 1" pages likely reflected in the site’s main menu, and further pages within.

The CMS doesn’t mandate using this tree structure but we find it helps organize larger websites. For developers, it also helps in automatically generating menus, breadcrumbs, listings, and other site navigation features. Our developer documentation covers more of the [page tree theory](https://docs.wagtail.org/en/stable/reference/pages/theory.html).

In the CMS interface, the **Page explorer** allows navigating the site in this tree structure:

![The page explorer with the home page highlighted](https://guide-media.wagtail.org/images/The_page_explorer_with_the_home_page_highlight.width-900_fOh4v2u.png)

### Nature of the relationship between Wagtail pages

To talk about specific areas within the page tree, we use the metaphor of a parent-child relationship between pages. A Wagtail parent page has within it one or more child pages. For instance, in the Admin interface of the Bakery demo, if you click **Pages** from the [Sidebar](/en/how-to-guides/find-your-way-around/), the [Sidebar](/en/how-to-guides/find-your-way-around/) extends to show you the *Welcome to the Wagtail Bakery* page. The *Welcome to the Wagtail Bakery* homepage is a parent page. Clicking it takes you to its [Explorer page](/en/how-to-guides/find-your-way-around/), where you can see all the child pages within it.

## Page types

You can have different page types available for you to use in the Admin interface. Developers configure available page types when building the site.

Having multiple page types in your Admin interface allows you to choose the structure you want your page to adopt. You can choose a page type for your pages when you are creating them.

The page type of a parent page may differ from that of the child pages within it. For instance, in the [Admin interface](/en/concepts/wagtail-interfaces/) of the Bakery demo, the page type of the* Welcome to the Wagtail Bakery* page is *Home Page*. Its child page *Breads* has the *Breads index* page type, while *Blog*, another child page has the *Blog index* page type.

### Upstream: how-to-guides/manage-pages/markdown

# Manage pages

Page URL: https://guide.wagtail.org/en/how-to-guides/manage-pages/

## Create new pages

To create a new page, click the **Add** button at the top of page. This creates a child page of the section you are currently in. In this case, a child page of the **Breads** page. There are other actions relating to pages available in the **Actions** menu next to the Add button:

![Breads page listing with expanded three dots Actions menu in the header showing 7 different page actions One Add child page is highlighted in red](https://guide-media.wagtail.org/images/Breads_page_listing_with_expanded_three_dots_A.width-900_9Cddamn.png)

### Autosave

Added in Wagtail 7.3: When making changes to a new or existing page, the page editor will periodically automatically save the page contents. This functionality is available for all page types by default, as well as [snippets](/en/how-to-guides/manage-snippets/) when configured by site implementers.

![Autosave indicator in page editor, saved status](https://guide-media.wagtail.org/images/Autosave_indicator_-_saved.original.width-900.png)

In addition to autosaving, the editor will also alert users of possible concurrent editing conflicts when multiple users are working on the same content. And flag internet connectivity and network issues that pop up as you work.

## Edit existing pages

You can access an existing page's [edit screen](/en/concepts/wagtail-interfaces/) in three ways.

First, by clicking **… Actions** and then select the Edit option from the dropdown. Second, by clicking the page's title if you are accessing the page from its parent's Explorer page or in search results. Last, if you are accessing the page from the [Explorer page](/en/how-to-guides/find-your-way-around/) of its parent, you can hover over the page and then click Edit.

On the [edit screen](/en/concepts/wagtail-interfaces/), you can find the title of the page you are editing at the top of the page. If the page is already published, then you can find a link to the live version of the page at the top right of the page. To change the title of the page, click the title field and enter a new title.

![Page editor for Bread and Circuses page The form to the left and to the right the Preview side panel is expanded showing the page as it would appear to users on Mobile devices](https://guide-media.wagtail.org/images/Page_editor_for_Bread_and_Circuses_page_The_fo.width-900_cb8HY0Q.png)

## Validation errors

Clicking "Save draft" will save the latest changes as a draft, skipping form fields validation where possible. Clicking "Publish" always runs all available form field validation. When errors are present, they are all displayed directly within the form, with an overview message at the top of the page, including a shortcut to go to the first error:

![Validation error message on page publish with go to first error shortcut button](https://guide-media.wagtail.org/images/Validation_error_message_on_page_publish_with_.width-900.png)

---

## Available actions

While on the [edit screen](/en/concepts/wagtail-interfaces/), you can perform several actions, such as copying, moving, or deleting a page. To perform any of these actions, click **… Actions** at the top of the [edit screen](/en/concepts/wagtail-interfaces/) and select the applicable option from the dropdown.

## Edit block content

Wagtail’s block-based editing is called StreamField. It’s a key feature of the CMS, that gives editors creative control over content.

![Close-up of a rich text block with a text paragraph and then a thumbnail with a video Play symbol in the top right](https://guide-media.wagtail.org/images/Close-up_of_a_rich_text_block_with_a_text_para.width-900.png)

Within block-based StreamField, editors can:

- Insert blocks – as a list where all blocks are of the same type, or as a stream with multiple supported block types.
- Reorder blocks – with up and down controls, or drag and drop.
- Duplicate blocks - to speed up content entry.
- Remove blocks.

Within blocks, the same fields are used as other aspects of the page. Or often, blocks can be nested within other blocks.

The same block-based interface is also available for more structured data, often combined with [snippets](/en/how-to-guides/manage-snippets/), with minor differences in capabilities (for example absence of "duplicate" option:

![Authors block with two Authors child items each containing a People field The first blocks controls to the right are highlighted in red](https://guide-media.wagtail.org/images/Authors_block_with_two_Authors_child_items_eac.width-900.png)

### Block chooser

Clicking the "+" Add button, the block chooser appears. It allows the user to choose between available block types, which vary depending on configuration of the page and field.

![Block chooser in StreamField, with a block being previewed](https://guide-media.wagtail.org/images/block_chooser_and_preview_focus.width-900.png)

Added in Wagtail 6.4: If configured, blocks can display a preview of how they would display on the site and description of their intended use.

## Create and edit comments

To toggle on commenting mode, click **Comments** at the top of the [edit screen](/en/concepts/wagtail-interfaces/) page. Once commenting mode is on, you can create a new comment or reply to a comment by hovering over any commentable field to reveal the add comment icon.

![Screenshot of a Subtitle form field with a comment button next to it highlighted in red](https://guide-media.wagtail.org/images/Screenshot_of_a_Subtitle_form_field_with_a_com.width-900_debqfyS.png)

If there is no pre-existing comment in the field, click the add comment icon to create a new comment. However, if there is an existing comment, clicking either the field button or the comment brings the comment thread into focus. This allows you to add new replies.

![Two form fields with a comment pop-up off to the right side](https://guide-media.wagtail.org/images/Two_form_fields_with_a_comment_pop-up_off_to_t.width-900_wlOeHj8.png)

To comment on the text within the rich text field, highlight the text and then click the add comment icon to add an inline comment.

!["Heat is gradually" text selection within a rich text editor. Above the selection, the inline toolbar shows, with a "bubble" icon comment button to the right in teal](https://guide-media.wagtail.org/images/22Heat_is_gradually22_text_selection_within_a_.width-900_cemT3h0.png)

Alternatively, you can perform all of these actions using the comment shortcut, Ctrl + Alt + M on Windows and ⌘ + Alt + M on macOS.

To edit, delete, or resolve a comment, click the three vertical dots in the top right of an existing comment and select the applicable option. Saving the page after leaving a comment or replying to a comment saves the comment or reply.

![A comment pop-up, with its three dots "actions" menu expanded, with Edit, Delete, Resolve options](https://guide-media.wagtail.org/images/A_comment_pop-up_with_its_three_dots_22actions.width-900_SlOlf6V.png)

Note: Currently, fields inside **InlinePanels** and **ListBlocks** are uncommentable.

The arrow to the right of the comments icon shows the comment notifications
panel, where you can enable or disable email notifications for other users' comments on the page.

![Wide screenshot of the page editors tabs and the comment notifications switch off to the right](https://guide-media.wagtail.org/images/Wide_screenshot_of_the_page_editors_tabs_and_t.width-900_yxd4W35.png)

Note: You will always receive email notifications for threads you are part of, unless you opt out of all comment notifications in your account settings.

All participants in a thread will receive email notifications for new replies, even if they no longer have permission to edit the page.

## Concurrent editing notifications

![Concurrent editing warning dialog to prevent unintentional overrides](https://guide-media.wagtail.org/images/Concurrent_editing_warning_dialog_to_prevent_u.width-900.png)

When multiple users concurrently work on the same content, Wagtail displays notifications to inform them of potential editing conflicts. Those notifications initially appear as user avatars in the page header, each with a status tooltip.

When a user saves their work, other users are informed and presented with options: they can refresh the page to view the latest changes, or proceed with their own changes, overwriting the other user's work.

![Concurrent editing overwrite confirmation dialog](https://guide-media.wagtail.org/images/overwrite_confirmation_dialog.width-900.png)

Users are displayed as "active" in concurrent editing notifications until they switch to another application or close the browser tab, or after a set timeout.

## Manage page privacy

Users with publish permission on a page can set it to be private by clicking the ‘Change privacy’ control in the status panel. This sets a restriction on who is allowed to view the page, and its [child pages](/en/concepts/pages/). Several options are available:

- **Public**: the page is accessible to anyone who can access the website.
- **Accessible to any logged-in users:** The user must log in to view the page. All user accounts are granted access, regardless of permission level.
- **Accessible with a shared password:** The user must enter the given shared password to view the page. This is appropriate for situations where you want to share a page with a trusted group of people, but giving them individual user accounts would be overkill. The same password is shared between all users, and this works independently of any user accounts that exist on the site.
- **Accessible to users in specific groups:** The user must be logged in, and a member of one or more of the [specified groups](/en/how-to-guides/manage-users-and-roles/), in order to view the page.

Warning: Shared passwords should not be used to protect sensitive content, as the password is shared between all users, and stored in plain text in the database. Where possible, it’s recommended to require users log in to access private page content.

## **Manage page history**

Wagtail allows you to retrieve the version of the content you previously saved as a draft or published. You can do this by hovering over a page on the [Explorer page](/en/how-to-guides/find-your-way-around/) and clicking **More** from the resulting dropdown options. Alternatively, you can access the page history screen by clicking the **History** icon in the top-right corner when editing a page.

On the page's history screen, you can see all the actions previously done on that particular page and the users that carried out the actions. Also, you can see the date or time that the action occurred.

You can also search for specific versions of your content on the page history screen by applying a filter.

![Page history for Breads and circuses with a listing of actions and a filtering form to the right](https://guide-media.wagtail.org/images/Page_history_for_Breads_and_circuses_with_a_li.width-900_h1DdDZJ.png)

If you want to compare different draft versions, hover over the draft and click **Compare with previous version** or **Compare with current version**.

To replace the current version of the draft with a previous version, hover over the preferred version of your draft on the page history screen and click **Review this version**. Then click **Replace current version** located at the bottom of the screen. This action appears as a *Revert* action on the page history screen and you can always go back to review it.

![page history replace current draft](https://guide-media.wagtail.org/images/page_history_replace_current_draft_neqsiyo.width-900.png)

## Workflow

If the page is currently in a workflow, then you can see an additional indicator underneath the title showing the current workflow task. Clicking this shows more information about the page's progress through the workflow and any comments left by reviewers.

![The page editing form with its Info side panel opened to the right with a highlight on page workflow metadata](https://guide-media.wagtail.org/images/The_page_editing_form_with_its_Info_side_panel.width-900_IDKppPB.png)

If you have permission to perform moderation actions, for example, approval or requesting changes on the current task. In that case, you can see additional options in the action bar at the bottom of the page.

## Copy pages

Sometimes, you don't need to create a new page from scratch. For example, you may have several pages that are similar in terms of structure but differ in content. In that case, you can copy an existing page and only change the required parts.

![Copy action available when hovering over a page in an explorer page](https://guide-media.wagtail.org/images/Copy_action_available_when_hovering_over_a_pag.width-900_UEKIsmm.png)

To copy an existing page, hover over a page in an [Explorer page](/en/how-to-guides/find-your-way-around/), then click **More** and select **Copy**. Selecting **Copy** from the dropdown takes you to a form where you can enter the title and slug of the copy and also choose its parent page. You then get the option to publish the copy right away and an option to mark the copy as an alias of the original page. Once you have completed the form, click **Copy this page**.

![Copy page form with the options to change the title slug parent page published status and option to create an alias](https://guide-media.wagtail.org/images/Copy_page_form_with_the_options_to_change_the_.width-900_nri0WYZ.png)

Congratulations, you just copied a page. You can now find your copied page on the Explorer page.

## Alias pages

When copying a page, you have the option to mark it as an alias. The content of an aliased page always stays in sync with the original.

This is useful when you want a page to be available in multiple places. For example, if you have a page about Brioche as a child page of Breads, and you want to make the Brioche page available in the Pastries section. One way to do this is to create a copy of the Brioche page and change the parent page to the Pastries page. However, you now need to remember to update this copy each time you modify the original page. If you mark a copy as an alias, Wagtail automatically makes changes to the copy each time you modify and publish the original page.

Creating an alias for an existing page is similar to creating a copy. Hover over a page in the [Explorer page](/en/how-to-guides/find-your-way-around/), click **More**, and then select **Copy**. Selecting **Copy** takes you to the copy page form. On the copy page form, choose another page as the parent page by clicking Choose another page.

![Clicking the change button during the copy page form in order to change the parent of the copied page](https://guide-media.wagtail.org/images/Clicking_the_change_button_during_the_copy_pag.width-900_0wwrJ40.png)

Then, click the **Alias** checkbox and click **Copy this page** to complete the aliasing.

![Clicking on the Copy this page button to confirm aliasing](https://guide-media.wagtail.org/images/Clicking_on_the_Copy_this_page_button_to_confi.width-900_sIikjIn.png)

Congratulations, you just aliased a page. You can now find your aliased page on the [Explorer page](/en/how-to-guides/find-your-way-around/) of the parent page.

If you try to edit the aliased page, you get a notification that it's an alias of another page. To edit an aliased page, you have two options:

- Edit the original page. This option changes both the original page and the aliased page.
- Convert the alias page to an ordinary page, which is a copy of the original. If you choose this option, you must make manual changes to the alias page in order for it to be in sync with the original page.

## Page status and publishing

Unit: `page_status`

### Upstream: concepts/page-status/markdown

# Page status

Page URL: https://guide.wagtail.org/en/concepts/page-status/

> Page status has to do with the current state of your pages. Your pages can be in one of seven different states.

Page status has to do with the current state of your pages. Your pages can be in one of seven different states. They're as follows:

## Draft

A page is a *Draft* if it's newly created and saved as a *Draft*. The main takeaway here is that the page is new and you have never published it.

Pages with a *Draft* status are only available in your [Admin interface](/en/concepts/wagtail-interfaces/) and not on your live website.

## In moderation

A page assumes the status *In moderation* if you submit a page that you have never published for moderation.

The content of the page becomes available on your website only if a user with the right permissions approves the page. Once another user approves the page, the status changes to Live. By default, [Administrator](/en/how-to-guides/manage-users-and-roles/) and [Moderator](/en/how-to-guides/manage-users-and-roles/) users can approve pages in moderation.

## Scheduled

A page assumes the *Scheduled* state when you configure it for publication at a later date. The page locks itself until its publication, when it becomes *Live*.

## Expired

The page was Live, and subsequently unpublished because it had an expiry date set that has now passed. See [scheduled publishing](/en/concepts/scheduled-publishing/) for more information.

## Live

A page assumes the *Live* status if you publish it. This could either be by publishing a newly created page, edits of an existing page, a copied page, or an aliased page.

You can see the content of a *Live* page on your website.

## Live + Draft

The status of a page becomes *Live + Draft* if you have previously published it and then save an edit of the page as a draft.

In this instance, the previous version of the page remains available on your website, but the edits made to it won't be available on your website. To make the edits available on your website, the status of the page has to become *Live*. You can achieve this by going to the edit screen of the page and publishing it.

## Live + (another status)

A page could assume the status of *Live + (another status)* if you have previously published it and then perform another action on the already published page. For instance, a page becomes *Live + In moderation* if you have published it in the past and then submit an edit of it for moderation.

### Upstream: concepts/scheduled-publishing/markdown

# Scheduled publishing

Page URL: https://guide.wagtail.org/en/concepts/scheduled-publishing/

Wagtail supports scheduling content for new and existing pages, as well as when configured for [snippets](/en/how-to-guides/manage-snippets/). Page publishing can be scheduled through the *Set schedule* feature in the *Status* side panel of the *Edit* page (see [Manage pages](/en/how-to-guides/manage-pages/)).

## Scheduling content updates

The basic workflow is as follows:

- Scheduling is done by setting the *go-live at* field of the page and clicking *Publish*.
- Scheduling a revision for a page that is not currently live means that page will go live when the scheduled time comes.
- Scheduling a new version for a page that is already live means that the new version will be published when the time comes.
- If the page has a scheduled revision and you set another revision to publish immediately (i.e. clicking *Publish* with the *go-live at* field unset), the scheduled revision will be unscheduled.
- If the page has a scheduled revision and you schedule another revision to publish (i.e. clicking *Publish* with the *go-live at* field set), the existing scheduled revision will be unscheduled and the new revision will be scheduled instead.

Note that you have to click *Publish* after setting the *go-live at* field for the revision to be scheduled. Saving a draft revision with the *go-live at* field without clicking *Publish* will not schedule it to be published.

The *History* view for a given page will show which revision is scheduled and when it is scheduled. A scheduled revision in the list will also provide an *Unschedule* button to cancel it.

## Scheduled unpublishing

In addition to scheduling a page to be published, it is also possible to schedule a page to be unpublished by setting the *expire at* field. However, unlike with publishing, the unpublishing schedule is applied to the live page instance rather than a specific revision. This means that any change to the *expire at* field will only be effective once the associated revision is published (i.e. when the changes are applied to the live instance). To illustrate:

- Scheduled unpublishing is done by setting the *expire at* field of the page and clicking *Publish*. If the *go-live at* field is also set, then the unpublishing schedule will only be applied after the revision goes live.
- Consider a live page that is scheduled to be unpublished on e.g. 14 June. Then sometime before the schedule, consider that a new revision is scheduled to be published on a date that’s **earlier** than the unpublishing schedule, e.g. 9 June. When the new revision goes live on 9 June, the *expire at* field contained in the new revision will replace the existing unpublishing schedule. This means:
  - If the new revision contains a different *expire at* field (e.g. 17 June), the new revision will go live on 9 June and the page will not be unpublished on 14 June but will be unpublished on 17 June.
  - If the new revision has the *expire at* field unset, the new revision will go live on 9 June and the unpublishing schedule will be unset, thus the page will not be unpublished.
- Consider another live page that is scheduled to be unpublished on e.g. 14 June. Then sometime before the schedule, consider that a new revision is scheduled to be published on a date that’s **later** than the unpublishing schedule, e.g. 21 June. The new revision will not take effect until it goes live on 21 June, so the page will still be unpublished on 14 June. This means:
  - If the new revision contains a different *expire at* field (e.g. 25 June), the page will be unpublished on 14 June, the new revision will go live on 21 June and the page will be unpublished again on 25 June.
  - If the new revision has the *expire at* field unset, the page will be unpublished on 14 June and the new revision will go live on 21 June.

Once a page expires, its [page status](/en/concepts/page-status/) in the CMS changes to "Expired".

## Scheduling frequency

For scheduling to work, developers must have set up the [publish_scheduled](https://docs.wagtail.org/en/stable/reference/management_commands.html#publish-scheduled) management command. This can be run every hour, or every 15 minutes, or at any other interval depending on the needs of the website.

## Working with images

Unit: `images`

### Upstream: how-to-guides/manage-images/markdown

# Manage images

Page URL: https://guide.wagtail.org/en/how-to-guides/manage-images/

> If you want to edit, add or remove images from the CMS outside of the individual pages you can do so from the Images interface.

## Add, edit, and remove images

If you want to edit, add, or remove images from the [Admin interface](/en/concepts/wagtail-interfaces/) outside of the individual pages, you can do so from the [Images interface](/en/concepts/wagtail-interfaces/). To access the Images interface, click **Images** in the [Sidebar](/en/how-to-guides/find-your-way-around/).

![Images listing with header and images grid](https://guide-media.wagtail.org/images/Images_listing_with_header_and_images_grid_OFs.width-900.png)

Wagtail allows you to select multiple images from the Images interface at once. To do this, select the checkbox on the top left of each image block, then use the bulk actions bar at the bottom to perform an action on all selected images.

![Images listing with checkboxes shown next to images Five images are selected and a bottom menu shows different actions as well as a 5 images selected label](https://guide-media.wagtail.org/images/Images_listing_with_checkboxes_shown_next_to_i.width-900_uduIqfm.png)

Also, Wagtail allows you to edit the data associated with an image by clicking on the image to access its edit screen. Image data includes the title, the file, the collection associated with it, the associated tags, and the focal area.

## List layout

In addition to the default “grid” layout, this interface also supports viewing images in a list, like other listings. This can be useful when working with larger numbers of images.

![Images listing with header and images list](https://guide-media.wagtail.org/images/Images_listing_with_header_and_images_list.width-900.png)

## Image alt text

By default, Wagtail uses the image’s description field as alt text. Alt text is important for screen reader users accessing the site but also the CMS, to get a text description of the image contents.

![Image editing form for Olivia Ava image To the right of the form is an image preview focal point controls and metadata about the image](https://guide-media.wagtail.org/images/Image_editing_form_for_Olivia_Ava_image_To_the.width-900_T2JPY0c.png)

It is also common for site implementers to customize this, either by adding a separate alt text field for all images, or where images are used.

So, to help screen reader users better understand your images, ensure you provide image descriptions or explicitly mark images that are purely decorative.

Warning: Changing the file will change it on all pages that use the image.

## Set the focal area of an image

The Images interface allows you to set a focal area, which can affect how your image displays to visitors on the front end. If you crop your images in some way to make them fit into a specific shape, then the focal area defines the centre point from which you crop the images.

You can set the focal area of an image by clicking the image to access its [edit screen](/en/concepts/wagtail-interfaces/). Then drag a marquee around the most significant element of the image, and then click **Save** to save it. Once you set the focal area of an image and save it, you can see the most significant element of the image on the front end.

To remove the focal area, click **Remove focal area** in the [edit screen](/en/concepts/wagtail-interfaces/).

## Image format requirements

By default, Wagtail supports image uploads in the following file formats: AVIF, GIF, JPG, JPEG, PNG, WebP. Site implementers can also allow fewer formats, or add support for HEIC / HEIF. Wagtail will then convert images to the appropriate format for site users based on configuration by developers.

Wagtail also optimizes image quality based on the needs of site users, per the configuration done by developers. By default, images use a "safe for web" quality setting to apply compression suitable for most use cases from thumbnails to photography. Developers can override this default configuration wherever images are in use, or even display images with "lossless" quality.

### File size requirements

By default, Wagtail limits image uploads to a maximum of 10MB. It also restricts uploading of images larger than 128 megapixels (close to 16K resolution).

## Working with documents

Unit: `documents`

### Upstream: how-to-guides/manage-documents/markdown

# Manage documents

Page URL: https://guide.wagtail.org/en/how-to-guides/manage-documents/

> Documents such as PDFs can be managed from the Documents interface, available in the left-hand menu.

You can manage documents such as PDF files from the [Documents interface](/en/concepts/wagtail-interfaces/). To access the Documents interface, click **Documents** in the [Sidebar](/en/how-to-guides/find-your-way-around/). This interface allows you to view, add, and remove documents from the Admin interface.

![Documents listing with Search field in header Add document button and a Collections dropdown Underneath are 2 rows of documents with a header row above](https://guide-media.wagtail.org/images/Documents_listing_with_Search_field_in_header_.width-900_2st99KC.png)

Add documents by clicking **Add documents** at the top right of the documents interface. Search for previously added documents by entering the title of the document in the search bar. The results automatically update as you type. You can also filter the results by Collection by selecting a collection from the **Collection** dropdown preceding the documents list.

![Documents listing with two items one of which is selected with their left-hand checkbox Underneath an action menu shows different actions and the text 1 document selected](https://guide-media.wagtail.org/images/Documents_listing_with_two_items_one_of_which_.width-900_2mroCAB.png)

Select multiple documents by clicking the checkbox on the left side of each document, then use the bulk actions bar at the bottom to perform an action on all selected documents.

If you want to edit a document, click the title of the document. Doing this takes you to the [edit screen](/en/concepts/wagtail-interfaces/).

![Document editing form for a Cookbook Skillet Cornbread Document To the right we see the file size of 130 KB and a Usage Used 0 times label](https://guide-media.wagtail.org/images/Document_editing_form_for_a_Cookbook_Skillet_C.width-900_7iyqe53.png)

When editing a document, you can replace the file associated with that document record. This means you can update documents without having to update the pages they're on. Changing the file changes it on all pages that use the document. You can also change the collection of the document by clicking on the Collection dropdown on the edit page and selecting a new collection of your choice. Add or remove tags using the Tags field on the edit screen. Once you are done editing a document, save your edits by clicking **Save** at the bottom of the [edit screen](/en/concepts/wagtail-interfaces/).

To completely delete a document and its record, select the document by clicking the checkbox at the left-hand side of the document record row in the [Documents interface](/en/concepts/wagtail-interfaces/). Then click **Delete** from the action bar displayed at the bottom of the Documents interface.

![Screenshot of the document interface with a document selected and the Delete button in the action bar highlighted](https://guide-media.wagtail.org/images/Screenshot_of_the_document_interface_with_a_do.width-900_ExAbYK2.png)

You can also delete a document and its record from the [edit screen](/en/concepts/wagtail-interfaces/) when editing a document by clicking **Delete document** at the bottom of the [edit screen](/en/concepts/wagtail-interfaces/).

Warning: Deleted documents cannot be recovered.

## Working with snippets

Unit: `snippets`

### Upstream: how-to-guides/manage-snippets/markdown

# Manage snippets

Page URL: https://guide.wagtail.org/en/how-to-guides/manage-snippets/

> Snippets allow you to create elements on a website once and reuse them in multiple places.

## The use of snippets

Snippets allow you to create elements on a website once and reuse them in multiple places. You only have to change something in a snippet once, and the changes appear in all occurrences.

The use of snippets varies between websites. Wagtail developers use snippets for the following purposes:

- For blog post authors. As a result, you can add them to multiple pages and manage them from one place.
- For adverts. This way, you can apply them site-wide or on individual pages.
- To manage links in a global area of the site. For example, in the footer.
- For calls to action, such as newsletter sign-up blocks, that may be consistent across many different pages.

## The Snippets menu

You can access the snippets by clicking **Snippets** in the [Sidebar](/en/how-to-guides/find-your-way-around/). Clicking **Snippets** takes you to the [Snippets interface](/en/concepts/wagtail-interfaces/).

## Viewing snippets

Clicking a snippet type will display all of its items.

![Snippets listing for countries](https://guide-media.wagtail.org/images/Snippets_listing_for_countries.width-900.png)

In this listing view, it’s entirely up to site implementers to decide which attributes of the snippets are displayed, used for sorting, available for searching and filtering.

When configured this listing view can also be used to reorder the items of a snippet:

![Snippets listing for countries with manual reordering support](https://guide-media.wagtail.org/images/Snippets_listing_for_countries_with_manual_reo.width-900.png)

## Adding and editing

To add, edit, or delete a snippet, click the snippet type that interests you. Clicking the snippet type takes you to the [edit screen](/en/concepts/wagtail-interfaces/), from which you can add, edit, or delete a snippet. Hovering over an individual snippet displays the options to edit or delete that snippet. To add a new snippet to the snippet type, click **Add (snippet type)**.

![Snippets listing, with five rows. For each row, we show the snippets name and number of instances](https://guide-media.wagtail.org/images/Snippets_listing_with_five_rows._For_each_row_.width-900_rsCGlq7.png)

Warning: Editing a snippet changes it on all of the pages on which it appears. In the top-right corner of the Snippet [edit screen](/en/concepts/wagtail-interfaces/), you can see a label saying how many times you have used the snippet. Clicking this label displays a listing of all of these pages.

## Add snippets while editing a page

When editing a page, you may find yourself in need of a new snippet. Don't worry, Wagtail has this covered. You can create a new one without leaving the page you are editing.

Open the [Snippets interface](/en/concepts/wagtail-interfaces/) in a new tab while editing the page by pressing Ctrl+click in Windows or cmd+click in macOS. You can also open a new tab by right-clicking it and then selecting the **Open in new tab** option. Add the new snippet from this new tab as you normally would. Then return to your existing tab and reopen the Snippet chooser window by clicking **Snippets** from the [Sidebar](/en/how-to-guides/find-your-way-around/).

Congratulation, you can now see your new snippet, even though you didn’t leave the edit page.

![Snippet editing form for a People snippet instance. To the right of the form is a "Usage Used n times" label](https://guide-media.wagtail.org/images/Snippet_editing_form_for_a_People_snippet_inst.width-900.png)

Note: Even though this is possible, it is advisable to save your page as a draft as often as possible. This prevents you from accidentally exiting the edit page and losing your changes.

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

## Editor accessibility

Unit: `accessibility`

### Upstream: concepts/accessibility-features/markdown

# Accessibility features

Page URL: https://guide.wagtail.org/en/concepts/accessibility-features/

## Global navigation

Wagtail provides multiple navigation components that appear on most pages in the [Admin interface](/en/concepts/wagtail-interfaces/). These components are as follows:

### Skip link

![Wagtail dashboard with the skip link](https://guide-media.wagtail.org/images/Wagtail_dashboard_with_the_skip_link_VKexAHG.width-900.png)

The skip link appears as a **Skip to main content** button in the [Admin interface](/en/concepts/wagtail-interfaces/). If you press the **tab** key of your keyboard on a newly loaded page, the skip link will appear at the top-left corner of your screen. Once the **Skip link** appears, press the **enter** key to activate it. Activating the **Skip link** moves your keyboard focus to the main content of the current page you’re on. This way, you skip over the [Sidebar](/en/how-to-guides/find-your-way-around/) options to the main content.

### Collapsible sections

![Page editor for Breads and Circuses blog page with sections toggle button and anchor links highlighted](https://guide-media.wagtail.org/images/Page_editor_for_Breads_and_Circuses_blog_page_.width-900_QWaiZGW.png)

Collapsible sections make it easier to navigate forms. You can find Collapsible sections on the [Dashboard](/en/how-to-guides/find-your-way-around/) and forms to [manage pages](/en/how-to-guides/manage-pages/). You can use your mouse or keyboard to collapse or expand collapsible sections. The collapsible section anchor link also gives you the link to the section you are working to share with teammates or keep for later.

On forms, you can also **Collapse all** sections in one go, and then **Expand all** or expand individual sections as needed.

![Page editor for Breads and Circuses blog page with the collapse expand all having been clicked](https://guide-media.wagtail.org/images/Page_editor_for_Breads_and_Circuses_blog_page_.width-900_LfZLMSq.png)

### Session time limit

The **session time limit** in the Wagtail CMS works behind the scenes. A session is created when a user logs in. The default time limit is two weeks but can vary depending on the configuration of the CMS.

### Text search

Like most websites, Wagtail supports text search with the use of the Ctrl + F in Windows and **⌘ + F** on macOS. Using the text search feature in the Admin interface searches texts that match your search input in the current tab.

## Keyboard shortcuts

Find all shortcuts supported on your site with the "Keyboard shortcuts" item within the "Help" menu.

![Keyboard shortcuts dialog](https://guide-media.wagtail.org/images/Keyboard_shortcuts_dialog_tWoC6ww.width-900.png)

### Page-level keyboard shortcuts

On all screens, we support:

- ? to show keyboard shortcuts
- / to focus the search
- \[ to expand or collapse the main sidebar.
- Esc to close modal dialogs

On the Edit screen, Wagtail supports additional page-level keyboard shortcuts. These shortcuts are as follows:

- **⌘ + P** / **Ctrl + P**: This shortcut opens up the Live preview. With the Live preview, you can view the structure of your content in different screen sizes.
- **⌘ + S** / **Ctrl + S**: This shortcut saves your work as a draft.
- \] to expand or collapse the mini-map.

### Rich text keyboard shortcuts

Within rich text fields, a large number of shortcuts are available, depending on what type of formatting is enabled within the field. For a full reference, see the [Draftail keyboard shortcuts documentation](https://www.draftail.org/docs/keyboard-shortcuts).

Here are common formatting shortcuts:

- Paste a URL over selected text to create a link: Ctrl + V / ⌘ + V
- Insert or edit link with the chooser dialog: Ctrl + K / ⌘ + K
- Open link: Alt + ↵ / ⌥ + ↵
- Insert horizontal rule: insert `---`
- Text formatting (if enabled)
  - Bold: Ctrl + B / ⌘ + B, or insert `**`
  - Italic: Ctrl + I / ⌘ + I, or insert `_`
  - Underline: Ctrl + U / ⌘ + U
  - Monospace (code): Ctrl + J / ⌘ + J, or insert `` ` ``
  - Strikethrough: Ctrl + ⇧ + X / ⌘ + ⇧ + X, or insert `~`
  - Superscript: Ctrl + . / ⌘ + .
  - Subscript: Ctrl + , / ⌘ + ,
- Block formatting (if enabled)
  - Apply heading style \[1-6\]: Ctrl + Alt + \[1-6\] / ⌘ + ⌥ + \[1-6\], or insert `##`
  - Numbered list: Ctrl + ⇧ + 7 / ⌘ + ⇧ + 7, or insert `1.`
  - Bulleted list: Ctrl + ⇧ + 8 / ⌘ + ⇧ + 8, or insert `-`
  - Blockquote: insert `>`
  - Code block: insert ```` ``` ````
- Insert a comment (if enabled): Ctrl + Alt + M / ⌘ + ⌥ + M

### Bulk selection shortcut

On large listings with bulk editing checkboxes, Wagtail also supports "Shift+Click" selection to mark a large number of items as selected in one go. To use it, keep the Shift or ⇧ key pressed and click on one item to select preceding items.

## Edit screen features

The Edit screen accessibility features are specific to the [Edit screen](/en/concepts/wagtail-interfaces/). These features are as follows:

### Mini-map

The mini-map or “minimap” helps to easily navigate the sections of your content. Placed on the right-hand side of the [Edit screen](/en/concepts/wagtail-interfaces/), it contains a list of the different sections within the form and directly links to each of them. Toggle it with the dedicated button, or the \] keyboard shortcut.

The Mini-map also indicates the type of the different sections: headings, subheadings, and blocks within the content.

![Page editor for Breads and Circuses blog page with the minimap opened to the right focused on the toggle](https://guide-media.wagtail.org/images/Page_editor_for_Breads_and_Circuses_blog_page_.width-900_Ve7MRSW.png)

### Editing of headings and elements nesting in rich text fields

This feature allows screen reader users to detect different types of headings within a text block.

### Live preview

Live preview allows you to view the content structure of your work in different screen sizes. Live preview supports mobile, tablet, and desktop screen sizes.

### Command palette

Typing “/” within the body of your content reveals an interface called the Command palette. The Command palette contains features such as:

- Headings
- Numbered list
- Bulleted list
- Embed
- Link
- Document
- Image
- Blocks

## User account preferences

User account preferences are settings that are specific to your account. You can access your user account preferences and notification settings from [account settings](/en/reference/account-settings/).

## Browser-level user interface settings

Browser-level user interface settings are stored within your browser. You can adjust these settings based on your preference. If you reload the admin interface or log out and then log back in within the same browser, these settings will remain.

Browser-level user interface settings include the following accessibility settings:

### Sidebar expanded/collapsed

You can expand or collapse the [Sidebar](/en/how-to-guides/find-your-way-around/). Collapsing the Sidebar allows the [Dashboard](/en/how-to-guides/find-your-way-around/) to take up more screen space of the browser. This can also be done with the \[ keyboard shortcut.

![The Wagtail sidebar with its minimize control highlighted](https://guide-media.wagtail.org/images/The_Wagtail_sidebar_with_its_minimize_control_.width-900_EMtj2DT.png)

### Rich text toolbar pinned/unpinned

Highlighting text within a rich text field displays a toolbar above the highlighted content. This toolbar contains features such as text bold, text italic, and headings. You can pin this toolbar to be always visible to the top of all rich text fields if you prefer.

![Pin toolbar](https://guide-media.wagtail.org/images/Pin_toolbar.width-900.png)

### **Mini-map expanded/collapsed**

Like the *sidebar expanded/collapsed*, this feature keeps your mini-map opened or closed on your Edit screen, and will be saved across all of your editing sessions Toggle it with the dedicated button, or the \] keyboard shortcut.

![Page editor for Breads and Circuses blog page with the minimap opened to the right focused on the toggle](https://guide-media.wagtail.org/images/Page_editor_for_Breads_and_Circuses_blog_page_.width-900_Ve7MRSW.png)

### Side panel

The Edit screen has a top header. This toolbar contains the following options:

- **Status**: This indicates the current status of your page. For more information on the various page statuses available, read [Page status](https://guide.wagtail.org/en-latest/concepts/page-status/).
- **Live Preview**: Live preview allows you to preview content on different screen sizes.
- **Checks**: Automated checks flagging possible issues with the page content.
- **Comment**: This notifies and shows you the comments made on your content by teammates.

When you select an option in the toolbar, the selection opens up as a side panel. You can expand or collapse this Side panel, and which panel is active will be saved across editing sessions.

![The page editing form with its Info side panel opened to the right and the Info side panel toggle highlighted](https://guide-media.wagtail.org/images/The_page_editing_form_with_its_Info_side_panel.width-900_RDgRFkj.png)

## Content checks

Unit: `content_checks`

### Upstream: reference/content-checks/markdown

# Content checks

Page URL: https://guide.wagtail.org/en/reference/content-checks/

> A built-in content quality checker system to meet high standards on accessibility, SEO, tone of voice, and any other aspect of content performance.

Content quality checks are present in the CMS. Here are the checks available out of the box. Those checks are based on the content of the page as seen by users of the site, not what is editable in the CMS.

## Content metrics

Added in Wagtail 6.2: Wagtail calculates multiple metrics based on the page’s content, live in the page editor.

![Page editor for "Bread and Circuses" page. The form to the left, and to the right the Checks side panel is expanded, showing different metrics about the page](https://guide-media.wagtail.org/images/Page_editor_for_22Bread_and_Circuses22_page._T.width-900.png)

### **Words**

We calculate the number of words present in the "plain text" content, with no formatting counted. This calculation is done differently for all languages, based on language-specific rules.

### **Reading time**

We calculate reading time from word count, using different reading speeds for different languages. Out of the box, Wagtail supports reading speeds for:

- Arabic
- Chinese
- Dutch
- English
- Finnish
- French
- German
- Hebrew
- Italian
- Korean
- Spanish
- Swedish

Other languages default to the "English" reading speed factor.

### **Readability**

Added in Wagtail 7.2: We use the [LIX readability formula](https://en.wikipedia.org/wiki/Lix_\(readability_test\)), based on length of words and sentences. Content scores worse when there is a high proportion of long sentences and long words.

To better understand the score for a page, copy the content as it’s displayed to site users into an external tool like the [Hemingway Editor](https://hemingwayapp.com/). This will give you more granular feedback on which parts of the content might need improvements.

## Content checker

To assess content quality, the **Checks** side panel runs automated content checks on the page content, with a primary focus on accessibility. The checker can help authors create more accessible by following best practices and accessibility standards like [WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/). The checker is based on the [Axe](https://github.com/dequelabs/axe-core) testing engine and scans the loaded page for errors.

![Accessibility checker showing one error with a heading hierarchy issue](https://guide-media.wagtail.org/images/Accessibility_checker_showing_one_error_with_a.width-900.png)

By default, the checker includes the following rules to find common accessibility issues in authored content:

- `button-name`: button elements must always have a text label.
- `empty-heading`: This rule checks for headings with no text content. Empty headings are confusing to screen readers users and should be avoided.
- `empty-table-header`: Table header text should not be empty
- `frame-title`: iframe elements must always have a text label.
- `heading-order`: This rule checks for incorrect heading order. Headings should be ordered in a logical and consistent manner, with the main heading (h1) followed by subheadings (h2, h3, etc.).
- `input-button-name`: input button elements must always have a text label.
- `link-name`: link elements must always have a text label.
- `p-as-heading`: This rule checks for paragraphs that are styled as headings. Paragraphs should not be styled as headings, as they don’t help users who rely on headings to navigate content.
- `alt-text-quality`: Ensures that image alt texts don’t contain anti-patterns like file extensions and underscores.
- `empty-meta-description`: Ensures any Search Engine Optimization (SEO) meta description tags present on the page contain content.

The checker supports custom rules, so projects may also include checks relating to other aspects of content quality such as adherence to a style guide (tone of voice alignment, flagging jargon), content size (limiting the use of heavy assets like images or videos), compliance. Or more advanced or opinionated checks about accessibility and SEO.
