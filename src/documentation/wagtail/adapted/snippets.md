# Working with snippets

Wagtail **Snippets** are shared structured records that can be reused elsewhere in Fommes.

Unlike a page, a snippet does not primarily represent a page in the Fommes page tree. It stores information that other pages, blocks, or records can reference.

## Find snippets

Select **Snippets** from the Sidebar.

Wagtail displays the snippet types available in Fommes. Select a type to see its existing records.

The information displayed in a snippet listing, and the available search, filtering, sorting, or ordering controls, depend on how that snippet type is configured.

## Add a snippet

Select the required snippet type and then **Add** to create a new record of that type.

Complete its fields and save it.

Once created, the snippet can be selected wherever Fommes provides a relationship to that snippet type.

## Create a snippet while editing

If you discover while editing a page that the snippet you need does not yet exist, you do not need to abandon the page.

Open the **Snippets** interface in another browser tab, create and save the required snippet, then return to the page you were editing and reopen its snippet chooser.

Save your page as a draft before switching away if necessary so that you do not lose unsaved work.

## Edit a snippet

Select an existing snippet to open its editing screen.

Changes are made to the shared record itself.

**Editing a snippet can therefore change every place in Fommes that uses that snippet.**

Where Wagtail provides usage information, use it to inspect where the snippet is currently referenced before making significant changes.

## Delete a snippet

Delete removes the shared snippet record rather than merely removing it from one particular page.

Before deleting a snippet, check whether it is currently used elsewhere.

If you only want to stop using the snippet in one place, remove the reference from that page or object instead of deleting the shared snippet.

## Fommes snippet types

Different Fommes snippet types have different purposes, fields, relationships, and rules.

This section explains only the common Wagtail operations for managing snippets.

See the **Snippet Guide** for what each Fommes snippet type represents, when it should be created, and how its fields should be used.
