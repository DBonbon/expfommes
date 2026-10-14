# Policy

Records a standing normative rule or principle that governs Fommes, within the policy tier and authority applicable to it.

**Choose a different page type when:**

- The act is a one-time decision rather than a standing norm; use Decision.
- You are explaining or applying an existing policy through a guideline or procedure; use the appropriate Decision type.
- You are granting authority or making an appointment; use Mandate.

When you open a Policy page in the editor, it has 7 tabs: **Content**, **Classification**, **Relationships**, **Enforcement**, **Governance**, **SEO** and **Settings**.

## Content

### Title

*Required · text field*

The page title as you'd like it to be seen by the public

### Display order

*Required · number · default: 10*

Gap-based (10, 20, 30...) — determines this rule's citation number among its siblings (e.g. the '4' in '1.2.4'). Independent of its position in the page tree/explorer.

### Tier

*Required · drop-down list · default: 2 — Rule*

Options: 0 — Constitutive, 1 — Principle, 2 — Rule.

A Tier 1 Principle needs a Legal ref (Relationships tab) before it can be published.

### Content

*Optional · block editor*

The rule itself — what it states.

Blocks available here: Text.

### Body why

*Optional · block editor*

Answers: what purpose does this rule serve?

Blocks available here: Text.

### Body how

*Optional · block editor*

Answers: what does this look like in practice?

Blocks available here: Text.

### Examples

*Optional · block editor*

Blocks available here: Example.

See: Block Guide (in preparation).

### Footnotes

Add as many entries as needed. Entries can be reordered.

- **Text** — Required · rich-text editor
- **ID** — Required. The ID of the footnote is shown in the rich text editor for reference.

See: [Footnotes](../shared/footnotes.md).

### Draft

*Optional · rich-text editor*

Add here your draft notes – this field will not be published online. This field is optional and can remain blank.

See: [Draft notes](../shared/draft.md).

## Classification

### Tags

*Optional · tags · select any number of items*

Free-form tags for this Policy. They are separate from the Topics and Categories used on other page types.

### Bindingness

*Optional · drop-down list · default: Must*

Options: Must, Should, May.

How strictly this is enforced.

### Applies to

*Optional · text area*

Which kinds of content this rule governs. A rule normally applies to everything; fill this in only for a special case.

### Audience scope

*Optional · text area*

Which members this rule applies to. A rule normally applies to all members, or to all members of the group concerned; fill this in only for a special case.

### Jurisdiction

*Optional · text area*

Geographic or organizational scope, if this rule is limited to one region or sub-community. On a single online platform this is rarely needed — leave as default ('global') unless there's a genuine regional/organizational limitation.

## Relationships

### Legal ref

*Optional · search-as-you-type selector · select any number of Policy pages*

The norm(s) this Policy derives its authority from. Required for Tier 1 Principles: a Tier 1 Principle can be published once this is set. Optional for Tier 0 and Tier 2.

### Cross links

*Optional · block editor*

Blocks available here: Cross Link.

See: Block Guide (in preparation).

### Enforcement ref

*Optional · chooser · select one item*

Default sanction level if this rule is violated

## Enforcement

### Severity weight

*Optional · number*

Relative severity score, used for scoring/prioritization if applicable

### First offense action

*Optional · chooser · select one item*

Sanction applied on first confirmed violation

### Repeat offense action

*Optional · chooser · select one item*

Sanction applied on repeat violations

### Appealable

*Optional · checkbox · default: checked*

If checked, a sanction issued under this rule can be appealed by the sanctioned user. Default (checked) reflects a general presumption of appeal rights.

### Auto detectable

*Optional · checkbox*

Whether violations of this rule are the kind an automated system could flag on its own (e.g. a content filter), as opposed to requiring human review. Only meaningful once/if automated moderation tooling exists.

## Governance

### Superseded by

*Optional · search-as-you-type selector · select one Policy page*

If this Rule has been replaced, the Rule that replaces it. Setting this automatically marks this Rule's status as Superseded on save.

### Review cycle

*Optional · drop-down list · default: None*

Options: Annual, On Trigger, None.

How often this rule should be reviewed

### Next review date

*Optional · date picker*

Scheduled next review date

### Public comment period

*Optional · block editor*

Blocks available here: Public Comment Period.

See: Block Guide (in preparation).

### Changelog

Each entry records a Version and a Change reason. The date and editor are recorded automatically.

Add as many entries as needed.

- **Version** — Required · number
- **Change reason** — Required · text field

## SEO

The SEO tab sets the page's web address and how the page appears in search results and when it is shared on social media.

See: [SEO and social sharing](../shared/seo.md).

On this page the SEO tab contains:

- Slug (required)
- Google: Title tag, Meta description
- Facebook: Facebook title, Facebook description, Og image
- Twitter: Twitter title, Twitter description, Twitter image
- Robot settings: No index, No follow, Canonical link

## Settings

The Settings tab holds scheduled publishing, comments and menu options.

See: [Publishing and page settings](../shared/settings.md).

On this page the Settings tab contains:

- Go live date/time
- Expiry date/time
- Show in menus
- Is nav group

## Notes for this page

- Status is filled in automatically, from Superseded by and the page's live state.

## Page location

A Policy page can be created beneath: Domain, Policy Index.

No pages can be created beneath a Policy page.

To see what can be created beneath a page, open it in the page explorer and choose **Add child page**: the list shows exactly the page types allowed there.

## Related guidance

- Choosing what to create (in preparation)
- Block Guide (in preparation)
- [Footnotes](../shared/footnotes.md)
- [Draft notes](../shared/draft.md)
- [SEO and social sharing](../shared/seo.md)
- [Publishing and page settings](../shared/settings.md)
