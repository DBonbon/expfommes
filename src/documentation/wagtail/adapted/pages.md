# Working with pages

Pages are the main structural content objects in Fommes. Wagtail organizes them in a **page tree**, where pages can contain child pages and those children can in turn contain further pages.

The page tree determines where content is located in the administration interface. Fommes also uses this structure for relationships between particular types of content.

## Parent and child pages

When you create a page, you create it as a **child of an existing page**.

Navigate in the Explorer to the page under which the new page should belong, then select **Add child page**.

Wagtail only offers page types that are allowed at that position in the Fommes structure.

If you are unsure which type of page you should create, consult **Choosing what to create** before proceeding.

## Page types

Fommes has different page types for different purposes.

A page type determines things such as:

- where the page can be created;
- what kinds of children it can contain;
- which fields and content blocks are available;
- which relationships it can have with other Fommes objects;
- any special validation or automatic behaviour attached to it.

The **Page Type Guide** documents these capabilities for each type.

Choosing a page type is therefore different from learning how to operate the Wagtail editor. This section explains the common Wagtail operations; the Page Type Guide explains the particular object you are editing.

## Editing a page

Open a page by selecting its title from the Explorer, search results, or another Wagtail page listing.

The editing screen contains the fields and content areas configured for that page type.

For an existing published page, Wagtail can also provide access to its live version.

## Validation

Fommes pages can contain required fields and other validation rules.

When Wagtail detects a validation problem, it identifies the affected field and displays an error in the editing interface.

Publishing performs the validations required for the page to become valid public content. A page that cannot pass its required validation cannot be published successfully.

Some Fommes page types have additional rules beyond ordinary required fields. These are documented in their Page Type Guide.

## Block-based content

Many Fommes pages contain a block-based editing area powered by Wagtail **StreamField**.

Where available, you can generally:

- add a block from the available block types;
- reorder blocks;
- duplicate blocks where supported;
- remove blocks;
- edit the fields contained within a block.

The blocks available depend on the page type and on the particular content field.

This section only describes how the block editor works. See the **Block Guide** for what individual Fommes blocks mean and when they should be used.

## Comments

Where commenting is available, use **Comments** on the editing screen to discuss particular fields or content with other editors.

Comments can be replied to and resolved without becoming part of the published page content.

## Simultaneous editing

More than one user may sometimes open the same content for editing.

Wagtail can warn editors about concurrent activity and potential conflicts. If another user saves changes while you are working, review the warning carefully before choosing whether to refresh or continue with your own version.

## Other page actions

Depending on your permissions and the page concerned, Wagtail may provide additional actions such as:

- previewing;
- publishing or unpublishing;
- viewing page history and previous revisions;
- copying;
- moving;
- deleting;
- changing the order of child pages.

These operations are covered separately so that their instructions do not need to be repeated in every Page Type Guide.
