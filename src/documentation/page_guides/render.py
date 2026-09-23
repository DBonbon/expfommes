# src/documentation/page_guides/render.py
"""
Page Guide assembly: backend state + Page Catalog + human guidance -> reader Markdown.

Facts come only from page_guides/backend-state.json and the Page Catalog; human
guidance adds meaning. Output is deterministic and free of implementation names.
"""
import re

# Reader wording for admin controls (presentation only; unknown controls are not named).
CONTROLS = {
    "TextInput": "text field",
    "AdminAutoHeightTextInput": "text field",
    "Textarea": "text area",
    "SlugInput": "text field",
    "URLInput": "web address",
    "EmailInput": "email address",
    "NumberInput": "number",
    "DraftailRichTextArea": "rich-text editor",
    "BlockWidget": "block editor",
    "CheckboxInput": "checkbox",
    "CheckboxSelectMultiple": "checkboxes",
    "Select": "drop-down list",
    "SelectMultiple": "multiple-choice list",
    "RadioSelect": "radio buttons",
    "AdminImageChooser": "image chooser",
    "AdminDocumentChooser": "document chooser",
    "AdminPageChooser": "page chooser",
    "AdminSnippetChooser": "chooser",
    "AdminDateInput": "date picker",
    "AdminDateTimeInput": "date and time picker",
    "AdminTimeInput": "time picker",
    "AdminTagWidget": "tags",
    "Autocomplete": "search-as-you-type selector",
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def page_file(name):
    return f"{slug(name)}.md"


class Renderer:
    def __init__(self, guide_state, catalog_state, catalog_entries, guidance):
        self.guides = guide_state["pages"]
        self.catalog_state = catalog_state["pages"]
        self.catalog = catalog_entries                  # label -> catalog.yaml entry
        self.guidance = guidance
        self.rendered = set(guidance.pages)             # pages that get a guide

    # ------------------------------------------------------------ naming / references
    def name(self, label):
        entry = self.catalog.get(label) or {}
        if entry.get("name"):
            return entry["name"]
        record = self.catalog_state.get(label)
        return record["display_name"] if record else label.rsplit(".", 1)[-1]

    def ref(self, ref, from_shared=False):
        kind, _, target = ref.partition(":")
        if kind == "shared":
            unit = self.guidance.shared[target]
            if unit.get("status") == "planned":
                return f"{unit['title']} (in preparation)"
            prefix = "" if from_shared else "shared/"
            return f"[{unit['title']}]({prefix}{target}.md)"
        name = self.name(target)
        if target in self.rendered:
            return f"[{name} page guide]({page_file(name)})"
        return f"{name} page guide (not yet available)"

    # ------------------------------------------------------------ field wording
    def meta(self, field):
        parts = ["Required" if field.get("required") else "Optional"]
        control = CONTROLS.get(field.get("widget"))
        if control:
            parts.append(control)
        rel = field.get("relation")
        if rel:
            parts.append(self.relation_text(rel))
        if field.get("read_only"):
            parts.append("read-only")
        return "*" + " · ".join(parts) + "*"

    def relation_text(self, rel):
        target = rel.get("target") or rel.get("page_catalog_relation", "").split("->", 1)[-1]
        many = rel.get("cardinality") == "many"
        if rel.get("kind") == "page":
            noun = f"{self.name(target)} page{'s' if many else ''}"
        elif rel.get("kind") in ("image", "document"):
            noun = f"{rel['kind']}{'s' if many else ''}"
        else:
            noun = "items" if many else "item"
        return f"select {'any number of' if many else 'one'} {noun}"

    def body_text(self, field):
        sf = field["streamfield"]
        labels = {b["name"]: b["label"] or b["name"] for b in sf["blocks"]}
        groups = {}
        for block in sf["blocks"]:
            groups.setdefault(block["group"] or "Other", []).append(block["label"] or block["name"])
        lines = ["Add content blocks from the block picker. The blocks available on this page "
                 "are grouped as follows:", ""]
        lines += [f"- **{g}:** {', '.join(names)}" for g, names in groups.items()]
        limits = []
        if sf.get("min_num"):
            limits.append(f"at least {sf['min_num']} block{'s' if sf['min_num'] != 1 else ''} in total")
        if sf.get("max_num"):
            limits.append(f"at most {sf['max_num']} block{'s' if sf['max_num'] != 1 else ''} in total")
        for name, counts in sf.get("block_counts", {}).items():
            label = labels.get(name, name)
            for bound, word in (("min_num", "at least"), ("max_num", "at most")):
                if counts.get(bound):
                    n = counts[bound]
                    limits.append(f"{word} {n} {label} block{'s' if n != 1 else ''}")
        if limits:
            lines += ["", "Limits on this page: " + "; ".join(limits) + "."]
        return lines

    def field_section(self, field, spec, level="###"):
        out = [f"{level} {field['label']}", "", self.meta(field), ""]
        if spec.get("text"):
            out += [" ".join(spec["text"].split()), ""]
        elif field.get("help_text"):
            out += [field["help_text"], ""]
        if field.get("streamfield"):
            out += self.body_text(field) + [""]
        for ref in spec.get("see") or []:
            out += [f"See: {self.ref(ref)}.", ""]
        return out

    # ------------------------------------------------------------ tab summaries
    def outline(self, nodes, fields):
        items = []
        for node in nodes:
            if "field" in node:
                f = fields[node["field"]]
                items.append(f["label"] + (" (required)" if f.get("required") else ""))
            elif node.get("children"):
                inner = self.outline(node["children"], fields)
                if node.get("heading"):
                    items.append(f"{node['heading']}: {', '.join(inner)}")
                else:
                    items.extend(inner)
        return items

    # ------------------------------------------------------------ page guide
    def render_page(self, label):
        entry = self.guides[label]
        human = self.guidance.pages[label]
        field_guidance = human.get("fields") or {}
        tab_guidance = human.get("tabs") or {}
        cat = self.catalog.get(label) or {}
        record = self.catalog_state[label]
        name = self.name(label)
        fields = {f["name"]: f for f in entry["fields"]}
        refs_seen = []

        def remember(refs):
            for r in refs or []:
                if r not in refs_seen:
                    refs_seen.append(r)

        out = [f"# {name}", ""]
        if cat.get("purpose"):
            out += [" ".join(cat["purpose"].split()), ""]
        if cat.get("do_not_choose_when"):
            out += ["**Choose a different page type when:**", ""]
            out += [f"- {line}" for line in cat["do_not_choose_when"]] + [""]
        remember(["shared:choosing-what-to-create"])

        tabs = [t.get("heading") for t in entry["interface"]]
        tab_list = ", ".join(f"**{t}**" for t in tabs[:-1]) + (f" and **{tabs[-1]}**" if len(tabs) > 1 else f"**{tabs[0]}**")
        out += [f"When you open a {name} page in the editor, it has {len(tabs)} tab{'s' if len(tabs) != 1 else ''}: "
                f"{tab_list}.", ""]

        for tab in entry["interface"]:
            heading = tab.get("heading")
            tab_fields = [f for f in entry["fields"] if f["location"][:1] == [heading]]
            out += [f"## {heading}", ""]
            spec = tab_guidance.get(heading) or {}
            if spec.get("see"):                                    # shared tab: reference, list, specifics
                remember(spec["see"])
                for ref in spec["see"]:
                    kind, _, uid = ref.partition(":")
                    unit = self.guidance.shared.get(uid) if kind == "shared" else None
                    if unit and unit.get("summary"):
                        out += [" ".join(unit["summary"].split()), ""]
                    out += [f"See: {self.ref(ref)}.", ""]
                items = self.outline(tab.get("children", []), fields)
                if items:
                    out += [f"On this page the {heading} tab contains:", ""] + [f"- {i}" for i in items] + [""]
                for f in tab_fields:
                    if f["name"] in field_guidance:
                        remember(field_guidance[f["name"]].get("see"))
                        out += self.field_section(f, field_guidance[f["name"]])
            else:                                                  # page-specific tab: walk every field
                for f in tab_fields:
                    fspec = field_guidance.get(f["name"], {})
                    remember(fspec.get("see"))
                    out += self.field_section(f, fspec)
            for inline in entry.get("inlines", []):
                if inline["location"][:1] == [heading]:
                    out += self.inline_section(inline)

        notes = human.get("notes") or []
        if notes:
            out += ["## Notes for this page", ""] + [f"- {' '.join(n.split())}" for n in notes] + [""]

        out += ["## Page location", ""]
        structure = record["structure"]
        parents = [self.name(p) for p in structure["parent_page_types"] if not p.startswith("wagtailcore.")]
        children = [self.name(c) for c in structure["subpage_types"] if not c.startswith("wagtailcore.")]
        if not structure.get("is_creatable"):
            out += [f"A {name} page cannot be created in the editor.", ""]
        elif parents:
            out += [f"A {name} page can be created beneath: {', '.join(parents)}.", ""]
        if structure.get("max_count"):
            out += [f"At most {structure['max_count']} {name} page{'s' if structure['max_count'] != 1 else ''} "
                    "can exist on the site.", ""]
        if structure.get("max_count_per_parent"):
            out += [f"At most {structure['max_count_per_parent']} {name} page"
                    f"{'s' if structure['max_count_per_parent'] != 1 else ''} can exist beneath the same parent.", ""]
        out += [f"Beneath a {name} page you can create: {', '.join(children)}." if children
                else f"No pages can be created beneath a {name} page.", ""]
        add_child = self.guidance.shared.get("add-child-page")
        if add_child:
            out += [" ".join(add_child["summary"].split()), ""]

        out += ["## Related guidance", ""] + [f"- {self.ref(r)}" for r in refs_seen] + [""]
        return "\n".join(out).rstrip() + "\n"

    def inline_section(self, inline):
        label = inline.get("label") or inline["relation"]
        out = [f"### {label}", ""]
        limits = []
        if inline.get("min_num"):
            limits.append(f"at least {inline['min_num']}")
        if inline.get("max_num"):
            limits.append(f"at most {inline['max_num']}")
        out += [f"Add as many entries as needed{' (' + ', '.join(limits) + ')' if limits else ''}."
                + (" Entries can be reordered." if inline.get("can_order") else ""), ""]
        for f in inline.get("fields", []):
            out += [f"- **{f['label']}** — {self.meta(f).strip('*')}"
                    + (f". {f['help_text']}" if f.get("help_text") else "")]
        return out + [""]

    # ------------------------------------------------------------ shared units
    def render_shared(self, uid):
        unit = self.guidance.shared[uid]
        out = [f"# {unit['title']}", "", " ".join(unit["summary"].split()), ""]
        if unit.get("body"):
            out += [" ".join(unit["body"].split()), ""]
        return "\n".join(out).rstrip() + "\n"

    def render_all(self):
        """{relative path: markdown} for every guided page and every non-planned shared unit."""
        files = {}
        for label in sorted(self.guidance.pages):
            files[page_file(self.name(label))] = self.render_page(label)
        for uid in sorted(self.guidance.shared):
            if self.guidance.shared[uid].get("status") != "planned":
                files[f"shared/{uid}.md"] = self.render_shared(uid)
        return files
