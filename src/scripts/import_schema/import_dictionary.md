# Import dictionary

Generated from the code on 2026-12-04T18:02:45 — schema `88952d5644a77f04`. Do not edit by hand: regenerate it.

## How the import file works

The file is one JSON object: `{"pages": [...], "relationships": [...]}`.

**Page node**

| key | meaning |
|---|---|
| `model` | the page type name, exactly as listed below (for example `DomainPage`) |
| `action` | `create` or `update` |
| `client_key` | your own unique label for this node. Needed only if another node refers to it |
| `parent_id` | `create` only: id of an existing page to place the new page under |
| `parent_ref` | `create` only: `client_key` of an EARLIER node in the same file. Give exactly one of `parent_id` / `parent_ref` |
| `page_id` | `update` only: id of the existing page. An update never moves a page, so it carries no parent |
| `fields` | the page's fields, by the names in the field tables below |
| `footnotes` | optional, page types that support footnotes only: the page's footnotes (rule 12) |

**Rules**

1. A parent must come before its children in the file.
2. A page type may only be created under the parent types listed for it, and some types allow only a limited number of pages (shown per type).
3. A foreign-key field takes one id or `client_key`; a many-to-many field takes a list of them. A `client_key` can only point to a page defined in the same file. Ids must belong to an existing page of the right type, and must meet any filter shown in the field's description.
4. Fields marked **automated** (not editable, or not in the admin form) are filled by the system. Do not supply them. Numbers and references are assigned when a page is first published, so do not put numbers in titles.
5. A stream field is a list of blocks: `{"type": "<block name>", "value": ...}`. Only the block names shown for that field are valid. Inside a stream field, a page chooser needs the id of an existing page; a `client_key` does not work there.
6. A rich text field takes HTML; plain text is wrapped in `<p>` for you. Inside stream blocks, rich text must already be HTML.
7. Dates are `YYYY-MM-DD`; date-times are ISO 8601.
8. An update changes only the fields you give, starting from the newest draft of the page.
9. The file does not say whether pages are published. Everything arrives as a draft unless the import is run with publishing switched on.
10. Where a page type has conditional requirements (shown per type), the import checks them when publishing.
11. Formatting: only the formatting listed for a rich-text field or block is kept. Anything else is removed the next time an editor saves the page in the admin. `<strong>` and `<em>` are accepted and stored as `<b>` and `<i>`.
12. Footnotes (only for page types marked "supports footnotes" below): the page node carries `"footnotes": [{"key": "fn1", "text": "<p>Reference text</p>"}]`, and the text of a stream rich-text block cites one with `<footnote id="fn1"></footnote>`. The import creates the footnotes, replaces each key by a real id and numbers the labels. The same key may be cited more than once. Every footnote must be cited in a stream block (the body), and every citation must have a footnote. Footnotes cannot be cited in a plain rich-text field such as a summary, and `[^1]`-style markers are shown as plain text. On an update, the footnotes you list are added to the page; existing ones are kept.
13. Not supported in this file: inline child items (shown per type as "not supported"), tags, and image / document / snippet records that do not exist yet.


## Fields every page type has

| field | required | type | notes |
|---|---|---|---|
| `slug` | **yes** | text, max 255 characters | Unique among the pages with the same parent: lowercase letters, numbers and hyphens.; The name of the page as it will appear in URLs e.g http://domain.com/blog/[my-slug]/ |
| `title` | **yes** | text, max 255 characters | The page title as you'd like it to be seen by the public |
| `canonical_link` | no | text, max 200 characters |  |
| `og_description` | no | text, max 300 characters | Falls back to seo description if empty |
| `og_image` | no | id of an existing CustomImage | If you want to override the image used on Facebook for                     this item, upload an image here.                     The recommended image size for Facebook is 1200 × 630px |
| `og_title` | no | text, max 40 characters | Falls back to seo title if empty |
| `page_kind` | no | text, max 20 characters. One of: `home`, `hub`, `content`, `listing`, `detail`, `docs`, `search`, `form`, `dashboard`, `utility`, `error` | **automated** — do not supply |
| `robot_nofollow` | no | `true` / `false` | default: `false`; Check to add nofollow to robots |
| `robot_noindex` | no | `true` / `false` | default: `false`; Check to add noindex to robots |
| `search_description` | no | long text | The descriptive text displayed underneath a headline in search engine results. |
| `seo_title` | no | text, max 255 characters | The name of the page displayed on search engine results as the clickable headline. |
| `show_in_menus` | no | `true` / `false` | default: `false`; Whether a link to this page will appear in automatically generated menus |
| `twitter_description` | no | text, max 300 characters | Falls back to facebook description if empty |
| `twitter_image` | no | id of an existing CustomImage | Falls back to facebook image if empty |
| `twitter_title` | no | text, max 40 characters | Falls back to facebook title if empty |

## Page types

| page type | what it is | can be created under |
|---|---|---|
| [ArticlePage](#articlepage) | Article | MemberPage, SectionContentPage, SectionLandingPage |
| [DecisionPage](#decisionpage) | Decision | DomainPage |
| [DomainPage](#domainpage) | Domain Page | DomainPage, GovUnitPage, PolicyIndexPage |
| [FendAppPage](#fendapppage) | FendApp | SectionLandingPage |
| [FictionaryIndexPage](#fictionaryindexpage) | FictionaryIndex | SectionLandingPage |
| [FictionaryPage](#fictionarypage) | Fictionary | FictionaryIndexPage, MemberPage |
| [GovLandingPage](#govlandingpage) | Governance Landing | HomePage, MemberPage |
| [GovUnitIndexPage](#govunitindexpage) | Governmental Unit Index | GovLandingPage |
| [GovUnitPage](#govunitpage) | Governmental Unit | GovUnitIndexPage, GovUnitPage |
| [HomePage](#homepage) | Home | BasePage, DirectoryPage, EmailVerificationPage, LoginPage, Page, PasswordResetConfirmPage, PasswordResetPage, ProfilePage, RegisterPage, VerificationSentPage |
| [InitiativePage](#initiativepage) | Initiative | SpecificationPage |
| [MandatePage](#mandatepage) | Mandate | DomainPage, GovUnitPage |
| [MemberPage](#memberpage) | Member | MembersIndexPage |
| [MembersIndexPage](#membersindexpage) | Members | HomePage |
| [PolicyIndexPage](#policyindexpage) | Policy Index Page | GovLandingPage |
| [PolicyPage](#policypage) | Policy Page | DomainPage, PolicyIndexPage |
| [ProjectPage](#projectpage) | Project | SectionLandingPage |
| [SectionContentPage](#sectioncontentpage) | Section Content | GovUnitPage, MemberPage, MembersIndexPage, SectionContentPage, SectionLandingPage |
| [SectionIndexPage](#sectionindexpage) | Section Index | GovUnitPage, MemberPage, MembersIndexPage, SectionContentPage, SectionLandingPage |
| [SectionLandingPage](#sectionlandingpage) | Section Landing | HomePage, MemberPage, MembersIndexPage, SectionLandingPage |
| [SpecificationIndexPage](#specificationindexpage) | Specification Index Page | GovUnitPage |
| [SpecificationPage](#specificationpage) | Specification | SpecificationIndexPage |
| [ToolPage](#toolpage) | Tool | SectionLandingPage |
| [TopicPage](#topicpage) | Topic | MemberPage, SectionContentPage, SectionLandingPage |

## ArticlePage

- Label in the admin: Article
- Can be created under: MemberPage, SectionContentPage, SectionLandingPage
- Can contain: nothing (leaf)
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `cover_image` | no | id of an existing Image | Optional cover image. Used on article index page if no images are found in the article body. |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `featured` | no | `true` / `false` | default: `false` |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | **probably automated** — not in the admin form; leave it out unless you were told to set it; default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `language` | no | text, max 10 characters. One of: `en`, `fr`, `he`, `de`, `jp` | default: `"en"` |
| `post_date` | no | ISO 8601 date-time | default: `"(current date/time when the page is created)"` |
| `tags` | no | tags — not supported | Tags are not supported by the import. |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

- **Not supported:** inline items `categories` (ArticlePageCategory) cannot be set from the import file.

**Block structure of `body`**

- `body` — stream
  - `h1` — string
  - `h2` — string
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`, `<sup>`, `<sub>`, `<sup>`, `<sub>`; supports footnotes
  - `image_text` — struct; optional
    - `reverse` — boolean; optional
    - `text` — richtext; HTML
    - `image` — chooser; id of an existing CustomImage
  - `carousel_image` — struct; optional
    - `slides` — list; optional
      - `(each item)` — struct; optional
        - `image` — chooser; id of an existing CustomImage
        - `heading` — string; optional
        - `subtitle` — string; optional
  - `thumbnail_gallery` — list; optional
    - `(each item)` — chooser; id of an existing CustomImage
  - `diagram` — struct; optional
    - `diagram` — chooser; id of an existing record
    - `caption` — string; optional
  - `code` — struct; optional
    - `language` — choice; one of `bash`, `css`, `django`, `html`, `javascript`, `python`, `scss`
    - `code` — text
  - `manual_table` — struct; optional
    - `caption` — string; optional
    - `rows` — list; optional
      - `(each item)` — struct; optional
        - `title` — string
        - `description` — richtext; optional; HTML
        - `type` — choice; optional; one of `currency`, `price_range`, `percentage`, `integer`, `text`
        - `currency_sign` — string; optional; max 5 characters
        - `number` — decimal; optional
        - `number_to` — decimal; optional
        - `remark` — string; optional
        - `tags` — list; optional; Up to 5 tags
          - `(each item)` — struct; optional
            - `label` — string; optional; max 50 characters
            - `importance` — choice; one of `high`, `medium`, `low`
  - `spreadsheet` — struct; optional
    - `caption` — string; optional
    - `file` — chooser; id of an existing record
    - `sheet_name` — string; optional
    - `headers` — list; optional; Enter column headers — these define the columns shown to the frontend
      - `(each item)` — string
    - `data_start_row` — integer

## DecisionPage

- Label in the admin: Decision
- Can be created under: DomainPage
- Can contain: nothing (leaf)

| field | required | type | notes |
|---|---|---|---|
| `decision_text` | **yes** | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `summary` | **yes** | text, max 300 characters | Shown in listings/search to everyone permitted to read the record. |
| `attachments` | no | list of ids of existing CustomDocument |  |
| `decision_date` | no | date `YYYY-MM-DD` | **probably automated** — not in the admin form; leave it out unless you were told to set it; Automatically set to the date this record is first published. |
| `decision_type` | no | text, max 30 characters. One of: `general`, `procedure`, `architecture`, `guideline`, `strategy`, `practice`, `determination` | default: `"general"` |
| `effective_date` | no | date `YYYY-MM-DD` |  |
| `expiry_date` | no | date `YYYY-MM-DD` |  |
| `explains_policy` | no | id or `client_key` of a PolicyPage | The Policy this record explains or applies. Required for Guideline and Procedure records; not used for the other types. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `number` | no | whole number | **automated** — do not supply; Permanent number among its siblings. Assigned automatically at first publish; never changes. |
| `public_notice` | no | text, max 300 characters | Shown publicly only when the decision is restricted but its existence may be disclosed. |
| `revoked_by` | no | id or `client_key` of a DecisionPage | If this record has been revoked, the record that revoked it. Setting this automatically marks this record's status as Revoked on save. |
| `source_url` | no | text, max 200 characters |  |
| `status` | no | text, max 20 characters. One of: `draft`, `current`, `superseded`, `revoked` | **probably automated** — not in the admin form; leave it out unless you were told to set it; default: `"draft"`; Automatically derived — Draft while unpublished, Current once live, Superseded or Revoked when the corresponding field below is set. Not directly editable. |
| `status_note` | no | long text |  |
| `superseded_by` | no | id or `client_key` of a DecisionPage | If this record has been replaced, the record that replaces it. Setting this automatically marks this record's status as Superseded on save. |

- **Conditional requirement:** `explains_policy` is required when `decision_type` is one of guideline, procedure. Checked in the admin form and when the page is published.

## DomainPage

- Label in the admin: Domain Page
- Can be created under: DomainPage, GovUnitPage, PolicyIndexPage
- Can contain: DecisionPage, DomainPage, MandatePage, PolicyPage

| field | required | type | notes |
|---|---|---|---|
| `display_order` | no | whole number | default: `10`; Gap-based (10, 20, 30...) — determines this Domain's reference number among its sibling Domains (e.g. the '2' in '3.2.4'). Independent of its position in the page tree/explorer. |
| `intro` | no | text, max 255 characters |  |
| `is_constitutional_level` | no | `true` / `false` | default: `false`; Organizational folder only (e.g. 'Constitution', 'Principles') — exempt from requiring a legal reference. Leave off for real Domains/Subdomains. Set once at creation for foundational containers — should rarely need changing afterward, since constitutional-level items are already established. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `legal_ref` | no | list of ids / `client_key`s of PolicyPage | target must match {"tier": 1}; Principle(s) this Domain/Subdomain is grounded in. Required unless this is an organizational folder. |
| `notes` | no | long text | Freeform admin remarks about this Domain. Not published. |
| `number` | no | whole number | **automated** — do not supply; Permanent number among its siblings. Assigned automatically at first publish; never changes. |
| `show_in_frontend` | no | `true` / `false` | default: `true`; If off, this container is admin-only organisation and won't render on the public site. |

- **Conditional requirement:** `legal_ref` is required unless `is_constitutional_level` is true. Must be Tier 1 policies. Checked in the admin form; the import does not check it.

## FendAppPage

- Label in the admin: FendApp
- Can be created under: SectionLandingPage
- Can contain: nothing (leaf)

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | Add interactive applications (quizzes, tools, etc.) |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

**Block structure of `body`**

- `body` — stream; optional
  - `quiz` — struct; optional
    - `quiz_title` — string; max 200 characters
    - `quiz_description` — text; optional
    - `instructions` — string; optional; max 300 characters
    - `quiz_answer_type` — choice; one of `boolean`, `scale`, `dual_scale`, `multiple_choice`
    - `boolean_settings` — struct; optional; ⚠️ ONLY fill this if quiz_answer_type = 'boolean'
      - `option_a` — string; max 50 characters
      - `option_b` — string; max 50 characters
    - `scale_settings` — struct; optional; ⚠️ ONLY fill this if quiz_answer_type = 'scale'
      - `scale_label_low` — string; optional; max 100 characters
      - `scale_label_high` — string; optional; max 100 characters
    - `dual_scale_settings` — struct; optional; ⚠️ ONLY fill this if quiz_answer_type = 'dual_scale'
      - `left_label` — string; max 100 characters
      - `right_label` — string; max 100 characters
    - `multiple_choice_settings` — struct; optional; ⚠️ ONLY fill this if quiz_answer_type = 'multiple_choice'
      - `choices` — list; optional; Add 2-6 choice options (ONLY if quiz_answer_type = 'multiple_choice')
        - `(each item)` — struct; optional
          - `option_text` — string; max 200 characters
          - `option_image` — chooser; optional; id of an existing CustomImage
          - `score_value` — integer; optional
      - `allow_multiple_selection` — boolean; optional
    - `questions` — list; optional; Add your quiz questions (answer format is determined by quiz_answer_type above)
      - `(each item)` — struct; optional
        - `question_text` — string; max 500 characters
        - `question_image` — chooser; optional; id of an existing CustomImage
    - `show_score` — boolean; optional
    - `result_low` — text; optional
    - `result_medium` — text; optional
    - `result_high` — text; optional
    - `collect_user_name` — boolean; optional

## FictionaryIndexPage

- Label in the admin: FictionaryIndex
- Can be created under: SectionLandingPage
- Can contain: FictionaryPage
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) | Describe your page, briefly |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |

**Block structure of `body`**

- `body` — stream
  - `h1` — string
  - `h2` — string
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`, `<sup>`, `<sub>`, `<sup>`, `<sub>`; supports footnotes
  - `image_text` — struct; optional
    - `reverse` — boolean; optional
    - `text` — richtext; HTML
    - `image` — chooser; id of an existing CustomImage
  - `carousel_image` — struct; optional
    - `slides` — list; optional
      - `(each item)` — struct; optional
        - `image` — chooser; id of an existing CustomImage
        - `heading` — string; optional
        - `subtitle` — string; optional
  - `thumbnail_gallery` — list; optional
    - `(each item)` — chooser; id of an existing CustomImage
  - `diagram` — struct; optional
    - `diagram` — chooser; id of an existing record
    - `caption` — string; optional
  - `code` — struct; optional
    - `language` — choice; one of `bash`, `css`, `django`, `html`, `javascript`, `python`, `scss`
    - `code` — text
  - `manual_table` — struct; optional
    - `caption` — string; optional
    - `rows` — list; optional
      - `(each item)` — struct; optional
        - `title` — string
        - `description` — richtext; optional; HTML
        - `type` — choice; optional; one of `currency`, `price_range`, `percentage`, `integer`, `text`
        - `currency_sign` — string; optional; max 5 characters
        - `number` — decimal; optional
        - `number_to` — decimal; optional
        - `remark` — string; optional
        - `tags` — list; optional; Up to 5 tags
          - `(each item)` — struct; optional
            - `label` — string; optional; max 50 characters
            - `importance` — choice; one of `high`, `medium`, `low`
  - `spreadsheet` — struct; optional
    - `caption` — string; optional
    - `file` — chooser; id of an existing record
    - `sheet_name` — string; optional
    - `headers` — list; optional; Enter column headers — these define the columns shown to the frontend
      - `(each item)` — string
    - `data_start_row` — integer

## FictionaryPage

- Label in the admin: Fictionary
- Can be created under: FictionaryIndexPage, MemberPage
- Can contain: nothing (leaf)

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

**Block structure of `body`**

- `body` — stream; optional
  - `item` — struct; optional
    - `pos` — choice; one of `noun`, `verb`, `adj`, `adv`, `nm`, `ot`
    - `language` — choice; one of `en`, `fr`, `he`, `de`, `jp`
    - `title` — string; max 255 characters
    - `definition` — text; max 1000 characters
    - `motivation` — text; optional; max 5000 characters
    - `example` — text; optional; max 5000 characters
    - `synonyms` — list; optional
      - `(each item)` — string; optional

## GovLandingPage

- Label in the admin: Governance Landing
- Can be created under: HomePage, MemberPage
- Can contain: GovUnitIndexPage, PolicyIndexPage
- At most 1 page(s) of this type under one parent

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |

**Block structure of `body`**

- `body` — stream; optional
  - `hero` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `mobile_image` — struct; optional; Hero image (mobile)
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_position` — boolean; optional
    - `cta` — struct
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `tools_showcase` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — text; optional
    - `tools` — list; optional; List of tool teasers to showcase
      - `(each item)` — struct; optional
        - `heading` — string
        - `sub_heading` — string; optional
        - `image` — chooser; optional; id of an existing CustomImage
        - `link_page` — page; optional; id of an existing page
        - `link_url` — url; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `logos` — struct; optional
    - `heading` — string; optional
    - `logos` — list; optional; List of logos to display
      - `(each item)` — chooser; id of an existing CustomImage
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `embed` — url; optional

## GovUnitIndexPage

- Label in the admin: Governmental Unit Index
- Can be created under: GovLandingPage
- Can contain: GovUnitPage
- At most 1 page(s) of this type under one parent

| field | required | type | notes |
|---|---|---|---|
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |

## GovUnitPage

- Label in the admin: Governmental Unit
- Can be created under: GovUnitIndexPage, GovUnitPage
- Can contain: DomainPage, GovUnitPage, MandatePage, SectionContentPage, SectionIndexPage, SpecificationIndexPage
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `code` | **yes** | text, max 20 characters | Stable identifier used in decision references (e.g. MANAS, BOARD, DOC). Keep this fixed even if the unit's title changes later. |
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `deactivated_by` | no | id or `client_key` of a MandatePage | The Mandate record whose revocation deactivated this unit, if any. |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_active` | no | `true` / `false` | default: `true`; Unchecked automatically if the Delegation/Mandate that created this unit is revoked. |
| `is_constitutional_level` | no | `true` / `false` | default: `false`; This unit is established directly by the Constitution/Supreme Charter itself — exempt from requiring a Delegation Act. Leave off for units created by delegation from an existing body. Set once at creation for the foundational bodies — should rarely need changing afterward. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `legal_ref` | no | id or `client_key` of a MandatePage | The Delegation Act (Mandate) record that establishes this Governmental Unit. Required unless this is a constitutional body — see the 'Is constitutional level' setting below. |

- **Conditional requirement:** `legal_ref` is required unless `is_constitutional_level` is true. The Mandate that created the unit. Checked in the admin form; the page also requires it for any unit placed under another unit.

**Block structure of `body`**

- `body` — stream; optional
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`, `<sup>`, `<sub>`; supports footnotes
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `cta` — struct
    - `text` — string; optional; max 255 characters
    - `cta_page` — page; optional; id of an existing page
    - `cta_url` — url; optional
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `diagram` — struct; optional
    - `diagram` — chooser; id of an existing record
    - `caption` — string; optional
  - `manual_table` — struct; optional
    - `caption` — string; optional
    - `rows` — list; optional
      - `(each item)` — struct; optional
        - `title` — string
        - `description` — richtext; optional; HTML
        - `type` — choice; optional; one of `currency`, `price_range`, `percentage`, `integer`, `text`
        - `currency_sign` — string; optional; max 5 characters
        - `number` — decimal; optional
        - `number_to` — decimal; optional
        - `remark` — string; optional
        - `tags` — list; optional; Up to 5 tags
          - `(each item)` — struct; optional
            - `label` — string; optional; max 50 characters
            - `importance` — choice; one of `high`, `medium`, `low`
  - `spreadsheet` — struct; optional
    - `caption` — string; optional
    - `file` — chooser; id of an existing record
    - `sheet_name` — string; optional
    - `headers` — list; optional; Enter column headers — these define the columns shown to the frontend
      - `(each item)` — string
    - `data_start_row` — integer

## HomePage

- Label in the admin: Home
- Can be created under: BasePage, DirectoryPage, EmailVerificationPage, LoginPage, Page, PasswordResetConfirmPage, PasswordResetPage, ProfilePage, RegisterPage, VerificationSentPage
- Can contain: DirectoryPage, GovLandingPage, MembersIndexPage, SectionLandingPage

| field | required | type | notes |
|---|---|---|---|
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `sections` | no | list of blocks (see block structure below) | default: `[]` |

**Block structure of `sections`**

- `sections` — stream; optional
  - `hero` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `mobile_image` — struct; optional; Hero image (mobile)
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_position` — boolean; optional
    - `cta` — struct
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `tools_showcase` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — text; optional
    - `tools` — list; optional; List of tool teasers to showcase
      - `(each item)` — struct; optional
        - `heading` — string
        - `sub_heading` — string; optional
        - `image` — chooser; optional; id of an existing CustomImage
        - `link_page` — page; optional; id of an existing page
        - `link_url` — url; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `logos` — struct; optional
    - `heading` — string; optional
    - `logos` — list; optional; List of logos to display
      - `(each item)` — chooser; id of an existing CustomImage
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `embed` — url; optional

## InitiativePage

- Label in the admin: Initiative
- Can be created under: SpecificationPage
- Can contain: nothing (leaf)

| field | required | type | notes |
|---|---|---|---|
| `summary` | **yes** | text, max 300 characters |  |
| `body` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `dependencies` | no | list of ids / `client_key`s of InitiativePage | Other initiatives this one depends on. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `legal_refs` | no | list of ids / `client_key`s of DecisionPage |  |
| `number` | no | whole number | **automated** — do not supply; Permanent number among its siblings. Assigned automatically at first publish; never changes. |
| `priority` | no | text, max 20 characters. One of: `critical`, `high`, `normal`, `later` | default: `"normal"` |
| `sequence` | no | whole number |  |
| `status` | no | text, max 20 characters. One of: `draft`, `proposed`, `adopted`, `on_hold`, `superseded`, `completed`, `active` | default: `"proposed"` |
| `status_ref` | no | id or `client_key` of a DecisionPage |  |
| `supersedes` | no | id or `client_key` of a InitiativePage |  |

## MandatePage

- Label in the admin: Mandate
- Can be created under: DomainPage, GovUnitPage
- Can contain: nothing (leaf)

| field | required | type | notes |
|---|---|---|---|
| `end_date` | no | date `YYYY-MM-DD` |  |
| `governing_policy` | no | id or `client_key` of a PolicyPage | Optional — the Policy/Procedure governing this appointment, if any. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `legal_ref` | no | id or `client_key` of a DecisionPage | Optional — the Decision authorizing this Delegation. |
| `mandate_text` | no | rich text (HTML; plain text is wrapped in `<p>`) | The substance of the mandate: purpose, responsibilities, delegated authority, limitations and foundational standards. |
| `number` | no | whole number | **automated** — do not supply; Permanent number among its siblings. Assigned automatically at first publish; never changes. |
| `person` | no | id of an existing User | Required for Appointment. |
| `record_type` | no | text, max 20 characters. One of: `delegation`, `appointment` | default: `"delegation"` |
| `role_title` | no | text, max 255 characters | Required for Appointment. |
| `start_date` | no | date `YYYY-MM-DD` |  |
| `status` | no | text, max 20 characters. One of: `active`, `revoked` | default: `"active"` |

- **Conditional requirement:** `person` is required when `record_type` is "appointment". Checked in the admin form and when the page is published.
- **Conditional requirement:** `role_title` is required when `record_type` is "appointment". Checked in the admin form and when the page is published.

## MemberPage

- Label in the admin: Member
- Can be created under: MembersIndexPage
- Can contain: ArticlePage, FictionaryPage, GovLandingPage, SectionContentPage, SectionIndexPage, SectionLandingPage, TopicPage

| field | required | type | notes |
|---|---|---|---|
| `article_count` | no | whole number | **automated** — do not supply; default: `0`; Number of published articles |
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `brand_name` | no | text, max 255 characters | Optional brand display name |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `governance_enabled` | no | `true` / `false` | default: `false`; Lets this member create their own governance structures (constitution, registry, bodies). Turned on by Fommes staff, not by the member. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `logo` | no | id of an existing CustomImage | Optional logo for this member section |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |
| `user` | no | id of an existing User | Link this member page to a user account |

- **Not supported:** inline items `categories` (MemberPageCategory) cannot be set from the import file.

**Block structure of `body`**

- `body` — stream; optional
  - `hero` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `mobile_image` — struct; optional; Hero image (mobile)
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_position` — boolean; optional
    - `cta` — struct
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `tools_showcase` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — text; optional
    - `tools` — list; optional; List of tool teasers to showcase
      - `(each item)` — struct; optional
        - `heading` — string
        - `sub_heading` — string; optional
        - `image` — chooser; optional; id of an existing CustomImage
        - `link_page` — page; optional; id of an existing page
        - `link_url` — url; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `logos` — struct; optional
    - `heading` — string; optional
    - `logos` — list; optional; List of logos to display
      - `(each item)` — chooser; id of an existing CustomImage
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `embed` — url; optional

## MembersIndexPage

- Label in the admin: Members
- Can be created under: HomePage
- Can contain: MemberPage, SectionContentPage, SectionIndexPage, SectionLandingPage

| field | required | type | notes |
|---|---|---|---|
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |

## PolicyIndexPage

- Label in the admin: Policy Index Page
- Can be created under: GovLandingPage
- Can contain: DomainPage, PolicyPage
- At most 1 page(s) of this type under one parent

| field | required | type | notes |
|---|---|---|---|
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |

## PolicyPage

- Label in the admin: Policy Page
- Can be created under: DomainPage, PolicyIndexPage
- Can contain: nothing (leaf)
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `appealable` | no | `true` / `false` | default: `true`; If checked, a sanction issued under this rule can be appealed by the sanctioned user. Default (checked) reflects a general presumption of appeal rights. |
| `applies_to` | no | JSON value (list or object) | default: `["all"]`; Which CONTENT TYPES this rule governs (e.g. articles, comments, images). Distinct from audience_scope, which is about WHO the rule applies to, not what it applies to. |
| `audience_scope` | no | JSON value (list or object) | default: `["all_users"]`; Which USER GROUPS this rule applies to (e.g. all users, verified authors, editors). Distinct from applies_to, which is about WHAT CONTENT the rule governs, not who it applies to. |
| `auto_detectable` | no | `true` / `false` | default: `false`; Whether violations of this rule are the kind an automated system could flag on its own (e.g. a content filter), as opposed to requiring human review. Only meaningful once/if automated moderation tooling exists. |
| `bindingness` | no | text, max 10 characters. One of: `must`, `should`, `may` | default: `"must"`; How strictly this is enforced. |
| `body_how` | no | list of blocks (see block structure below) | Answers: what does this look like in practice? |
| `body_why` | no | list of blocks (see block structure below) | Answers: what purpose does this rule serve? |
| `content` | no | list of blocks (see block structure below) | The rule itself — what it states. |
| `cross_links` | no | list of blocks (see block structure below) |  |
| `display_order` | no | whole number | default: `10`; Gap-based (10, 20, 30...) — determines this rule's citation number among its siblings (e.g. the '4' in '1.2.4'). Independent of its position in the page tree/explorer. |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `enforcement_ref` | no | id of an existing SanctionRung | Default sanction level if this rule is violated |
| `examples` | no | list of blocks (see block structure below) |  |
| `first_offense_action` | no | id of an existing SanctionRung | Sanction applied on first confirmed violation |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `jurisdiction` | no | JSON value (list or object) | default: `["global"]`; Geographic or organizational scope, if this rule is limited to one region or sub-community. On a single online platform this is rarely needed — leave as default ('global') unless there's a genuine regional/organizational limitation. |
| `legal_ref` | no | list of ids / `client_key`s of PolicyPage | Norm(s) this derives its authority from. Required for Tier 1 Principles once published. |
| `next_review_date` | no | date `YYYY-MM-DD` | Scheduled next review date |
| `number` | no | whole number | **automated** — do not supply; Permanent number among its siblings. Assigned automatically at first publish; never changes. |
| `public_comment_period` | no | list of blocks (see block structure below) |  |
| `repeat_offense_action` | no | id of an existing SanctionRung | Sanction applied on repeat violations |
| `review_cycle` | no | text, max 20 characters. One of: `annual`, `on_trigger`, `none` | default: `"none"`; How often this rule should be reviewed |
| `severity_weight` | no | number | Relative severity score, used for scoring/prioritization if applicable |
| `status` | no | text, max 20 characters. One of: `draft`, `published`, `superseded` | **probably automated** — not in the admin form; leave it out unless you were told to set it; default: `"draft"`; Automatically derived — Draft while unpublished, Published once live, Superseded when Superseded By is set below. Not directly editable. |
| `superseded_by` | no | id or `client_key` of a PolicyPage | If this Rule has been replaced, the Rule that replaces it. Setting this automatically marks this Rule's status as Superseded on save. |
| `tier` | no | whole number. One of: `0`, `1`, `2` | default: `2`; Hierarchy level: 0 = Constitutive (highest authority), 1 = Principle, 2 = Rule. 0-indexed to match numbering used elsewhere in the system. |
| `topic_tags` | no | tags — not supported | Tags are not supported by the import. |

- **Conditional requirement:** `legal_ref` is required when `tier` is 1. Checked when the page is published, not when it is saved as a draft.
- **Not supported:** inline items `changelog_entries` (PolicyChangelogEntry) cannot be set from the import file.

**Block structure of `cross_links`**

- `cross_links` — stream; optional
  - `cross_link` — struct; optional
    - `rule` — page; id of an existing PolicyPage
    - `relation_type` — choice; one of `related`, `overlaps`, `depends_on`, `triggers`

**Block structure of `content`**

- `content` — stream; optional
  - `text` — richtext; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`; supports footnotes

**Block structure of `body_why`**

- `body_why` — stream; optional
  - `text` — richtext; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`; supports footnotes

**Block structure of `body_how`**

- `body_how` — stream; optional
  - `text` — richtext; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`; supports footnotes

**Block structure of `examples`**

- `examples` — stream; optional
  - `example` — struct; optional
    - `text` — text
    - `is_violation` — boolean; optional

**Block structure of `public_comment_period`**

- `public_comment_period` — stream; optional
  - `period` — struct; optional
    - `start_date` — date; optional
    - `end_date` — date; optional
    - `status` — choice; optional; one of `scheduled`, `open`, `closed`

## ProjectPage

- Label in the admin: Project
- Can be created under: SectionLandingPage
- Can contain: nothing (leaf)
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `author` | no | id of an existing User |  |
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | text, max 255 characters |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `meta` | no | list of blocks (see block structure below) | default: `[]` |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

**Block structure of `body`**

- `body` — stream; optional
  - `hero` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `mobile_image` — struct; optional; Hero image (mobile)
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_position` — boolean; optional
    - `cta` — struct
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`; supports footnotes
  - `carousel_image` — struct; optional
    - `slides` — list; optional
      - `(each item)` — struct; optional
        - `image` — chooser; id of an existing CustomImage
        - `heading` — string; optional
        - `subtitle` — string; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `tools_showcase` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — text; optional
    - `tools` — list; optional; List of tool teasers to showcase
      - `(each item)` — struct; optional
        - `heading` — string
        - `sub_heading` — string; optional
        - `image` — chooser; optional; id of an existing CustomImage
        - `link_page` — page; optional; id of an existing page
        - `link_url` — url; optional
  - `logos` — struct; optional
    - `heading` — string; optional
    - `logos` — list; optional; List of logos to display
      - `(each item)` — chooser; id of an existing CustomImage
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `embed` — url; optional

**Block structure of `meta`**

- `meta` — stream; optional
  - `meta` — struct; optional
    - `start_date` — date; optional
    - `release_date` — date; optional
    - `technologies` — list; optional
      - `(each item)` — string
    - `status` — choice; optional; one of `in_the_pipeline`, `in_development`, `released`, `archived`
    - `developers` — list; optional
      - `(each item)` — string
    - `project_type` — choice; optional; one of `app`, `game`, `quiz`, `tool`, `media`, `tutorial`, `api`, `experiment`, `art`, `sport`
    - `version` — string; optional

## SectionContentPage

- Label in the admin: Section Content
- Can be created under: GovUnitPage, MemberPage, MembersIndexPage, SectionContentPage, SectionLandingPage
- Can contain: ArticlePage, SectionContentPage, SectionIndexPage, TopicPage
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

**Block structure of `body`**

- `body` — stream; optional
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`, `<sup>`, `<sub>`; supports footnotes
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `cta` — struct
    - `text` — string; optional; max 255 characters
    - `cta_page` — page; optional; id of an existing page
    - `cta_url` — url; optional
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `diagram` — struct; optional
    - `diagram` — chooser; id of an existing record
    - `caption` — string; optional
  - `manual_table` — struct; optional
    - `caption` — string; optional
    - `rows` — list; optional
      - `(each item)` — struct; optional
        - `title` — string
        - `description` — richtext; optional; HTML
        - `type` — choice; optional; one of `currency`, `price_range`, `percentage`, `integer`, `text`
        - `currency_sign` — string; optional; max 5 characters
        - `number` — decimal; optional
        - `number_to` — decimal; optional
        - `remark` — string; optional
        - `tags` — list; optional; Up to 5 tags
          - `(each item)` — struct; optional
            - `label` — string; optional; max 50 characters
            - `importance` — choice; one of `high`, `medium`, `low`
  - `spreadsheet` — struct; optional
    - `caption` — string; optional
    - `file` — chooser; id of an existing record
    - `sheet_name` — string; optional
    - `headers` — list; optional; Enter column headers — these define the columns shown to the frontend
      - `(each item)` — string
    - `data_start_row` — integer

## SectionIndexPage

- Label in the admin: Section Index
- Can be created under: GovUnitPage, MemberPage, MembersIndexPage, SectionContentPage, SectionLandingPage
- Can contain: nothing (leaf)

| field | required | type | notes |
|---|---|---|---|
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `filter_topics` | no | list of ids / `client_key`s of TopicPage | Show all live articles tagged with any of these topics (site-wide). |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `page_type` | no | text, max 20 characters. One of: `article`, `tool`, `project`, `topic` | Type of pages to fetch and display as children. |
| `show_author_articles` | no | `true` / `false` | default: `false`; Show all articles belonging to the author who owns this page's branch. |

## SectionLandingPage

- Label in the admin: Section Landing
- Can be created under: HomePage, MemberPage, MembersIndexPage, SectionLandingPage
- Can contain: ArticlePage, FendAppPage, FictionaryIndexPage, ProjectPage, SectionContentPage, SectionIndexPage, SectionLandingPage, ToolPage, TopicPage

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

**Block structure of `body`**

- `body` — stream; optional
  - `hero` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `mobile_image` — struct; optional; Hero image (mobile)
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_position` — boolean; optional
    - `cta` — struct
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `tools_showcase` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — text; optional
    - `tools` — list; optional; List of tool teasers to showcase
      - `(each item)` — struct; optional
        - `heading` — string
        - `sub_heading` — string; optional
        - `image` — chooser; optional; id of an existing CustomImage
        - `link_page` — page; optional; id of an existing page
        - `link_url` — url; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `logos` — struct; optional
    - `heading` — string; optional
    - `logos` — list; optional; List of logos to display
      - `(each item)` — chooser; id of an existing CustomImage
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `embed` — url; optional

## SpecificationIndexPage

- Label in the admin: Specification Index Page
- Can be created under: GovUnitPage
- Can contain: SpecificationPage
- At most 1 page(s) of this type under one parent

| field | required | type | notes |
|---|---|---|---|
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |

## SpecificationPage

- Label in the admin: Specification
- Can be created under: SpecificationIndexPage
- Can contain: InitiativePage

| field | required | type | notes |
|---|---|---|---|
| `summary` | **yes** | text, max 300 characters |  |
| `body` | no | rich text (HTML; plain text is wrapped in `<p>`) |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `legal_refs` | no | list of ids / `client_key`s of DecisionPage | Decision(s) that adopted this specification. |
| `number` | no | whole number | **automated** — do not supply; Permanent number among its siblings. Assigned automatically at first publish; never changes. |
| `priority` | no | text, max 20 characters. One of: `critical`, `high`, `normal`, `later` | default: `"normal"` |
| `status` | no | text, max 20 characters. One of: `draft`, `proposed`, `adopted`, `on_hold`, `superseded`, `completed` | default: `"draft"` |
| `status_ref` | no | id or `client_key` of a DecisionPage | Decision responsible for the current on_hold/superseded/etc. status, if any. |
| `supersedes` | no | id or `client_key` of a SpecificationPage |  |

- **Not supported:** inline items `requirements` (SpecificationRequirement) cannot be set from the import file.

## ToolPage

- Label in the admin: Tool
- Can be created under: SectionLandingPage
- Can contain: nothing (leaf)
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `author` | no | id of an existing User |  |
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `draft` | no | rich text (HTML; plain text is wrapped in `<p>`) | Add here your draft notes – this field will not be published online. This field is optional and can remain blank. |
| `intro` | no | text, max 255 characters |  |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `meta` | no | list of blocks (see block structure below) | default: `[]` |
| `topics` | no | list of ids / `client_key`s of TopicPage |  |

**Block structure of `body`**

- `body` — stream; optional
  - `hero` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `mobile_image` — struct; optional; Hero image (mobile)
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_position` — boolean; optional
    - `cta` — struct
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`; supports footnotes
  - `carousel_image` — struct; optional
    - `slides` — list; optional
      - `(each item)` — struct; optional
        - `image` — chooser; id of an existing CustomImage
        - `heading` — string; optional
        - `subtitle` — string; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `tools_showcase` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — text; optional
    - `tools` — list; optional; List of tool teasers to showcase
      - `(each item)` — struct; optional
        - `heading` — string
        - `sub_heading` — string; optional
        - `image` — chooser; optional; id of an existing CustomImage
        - `link_page` — page; optional; id of an existing page
        - `link_url` — url; optional
  - `logos` — struct; optional
    - `heading` — string; optional
    - `logos` — list; optional; List of logos to display
      - `(each item)` — chooser; id of an existing CustomImage
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `embed` — url; optional

**Block structure of `meta`**

- `meta` — stream; optional
  - `meta` — struct; optional
    - `start_date` — date; optional
    - `release_date` — date; optional
    - `technologies` — list; optional
      - `(each item)` — string
    - `status` — choice; optional; one of `in_the_pipeline`, `in_development`, `released`, `archived`
    - `developers` — list; optional
      - `(each item)` — string
    - `project_type` — choice; optional; one of `app`, `game`, `quiz`, `tool`, `media`, `tutorial`, `api`, `experiment`, `art`, `sport`
    - `version` — string; optional

## TopicPage

- Label in the admin: Topic
- Can be created under: MemberPage, SectionContentPage, SectionLandingPage
- Can contain: nothing (leaf)
- Supports footnotes (rule 12)

| field | required | type | notes |
|---|---|---|---|
| `body` | no | list of blocks (see block structure below) | default: `[]` |
| `diagram` | no | id of an existing CustomDocument | Optional SVG diagram. Upload via Documents. |
| `is_nav_group` | no | `true` / `false` | default: `false`; ⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child. |
| `summary` | no | rich text (HTML; plain text is wrapped in `<p>`) | 2-4 sentences. Used in modal and inline previews. |
| `topic_type` | no | text, max 20 characters. One of: `concept`, `application`, `discussion` | default: `"concept"`; Type of topic: concept, application, or discussion. |

**Block structure of `body`**

- `body` — stream; optional
  - `paragraph` — richtext; HTML; allowed formatting: `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<b> / <strong>`, `underline`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`, `<footnote id="key"></footnote> (see rule 12)`, `<sup>`, `<sub>`; supports footnotes
  - `headline` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `icon` — struct; optional
      - `icon_name` — string; optional; max 100 characters
    - `dark_background` — boolean; optional
  - `highlight` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `image` — chooser; optional; id of an existing CustomImage
    - `media` — struct; optional
      - `image` — chooser; optional; id of an existing CustomImage
      - `diagram` — chooser; optional; id of an existing record
      - `caption` — string; optional
    - `image_on_right` — boolean; optional
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
  - `teaser` — struct; optional
    - `heading` — string
    - `sub_heading` — string; optional
    - `image` — chooser; optional; id of an existing CustomImage
    - `link_page` — page; optional; id of an existing page
    - `link_url` — url; optional
  - `icon_bullets` — struct; optional
    - `heading_label` — string; optional; max 255 characters
    - `heading` — string; max 255 characters
    - `sub_heading` — text; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `icon_bullets` — list; optional
      - `(each item)` — struct; optional
        - `icon` — struct; optional
          - `icon_name` — string; optional; max 100 characters
        - `heading_label` — string; optional; max 255 characters
        - `heading` — string; max 255 characters
        - `description` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
        - `cta` — struct; optional
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
    - `horizontal_layout` — boolean; optional
  - `FAQ` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `faqs` — list; optional; Frequently asked questions and answers
      - `(each item)` — struct; optional
        - `question` — string; max 255 characters
        - `answer` — text
  - `cta` — struct
    - `text` — string; optional; max 255 characters
    - `cta_page` — page; optional; id of an existing page
    - `cta_url` — url; optional
  - `standalone_cta` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — string; optional
    - `intro` — richtext; optional; HTML; allowed formatting: `<b> / <strong>`, `<i> / <em>`, `<a href>`, `<ul><li>`, `<ol><li>`
    - `cta` — struct; optional
      - `text` — string; optional; max 255 characters
      - `cta_page` — page; optional; id of an existing page
      - `cta_url` — url; optional
    - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
    - `cta_items` — list; optional; Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.
      - `(each item)` — struct; optional
        - `heading` — string; optional
        - `intro` — text; optional
        - `cta` — struct
          - `text` — string; optional; max 255 characters
          - `cta_page` — page; optional; id of an existing page
          - `cta_url` — url; optional
        - `button_style` — choice; optional; one of `primary`, `secondary`, `outline`
  - `video` — struct; optional
    - `heading` — string; optional
    - `sub_heading` — text; optional
    - `video` — chooser; optional; id of an existing Media
  - `diagram` — struct; optional
    - `diagram` — chooser; id of an existing record
    - `caption` — string; optional
  - `manual_table` — struct; optional
    - `caption` — string; optional
    - `rows` — list; optional
      - `(each item)` — struct; optional
        - `title` — string
        - `description` — richtext; optional; HTML
        - `type` — choice; optional; one of `currency`, `price_range`, `percentage`, `integer`, `text`
        - `currency_sign` — string; optional; max 5 characters
        - `number` — decimal; optional
        - `number_to` — decimal; optional
        - `remark` — string; optional
        - `tags` — list; optional; Up to 5 tags
          - `(each item)` — struct; optional
            - `label` — string; optional; max 50 characters
            - `importance` — choice; one of `high`, `medium`, `low`
  - `spreadsheet` — struct; optional
    - `caption` — string; optional
    - `file` — chooser; id of an existing record
    - `sheet_name` — string; optional
    - `headers` — list; optional; Enter column headers — these define the columns shown to the frontend
      - `(each item)` — string
    - `data_start_row` — integer

