from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.rules.rule_index import RuleIndexPage

class RuleIndexPageSerializer(BasePageSerializer):
    categories = serializers.SerializerMethodField()

    class Meta(BasePageSerializer.Meta):
        model = RuleIndexPage
        fields = BasePageSerializer.Meta.fields + ["categories"]

    def get_categories(self, page):
        from main.pages.rules.rule import RulePage

        rules = (
            RulePage.objects.child_of(page)
            .live()
            .select_related("category", "subsection_ref")
            .order_by("category__order", "subsection_ref__order", "display_order")
        )

        grouped = {}
        order_by_category = {}

        for rule in rules:
            if not rule.category:
                key = None
            else:
                key = rule.category.slug

            if key not in grouped:
                grouped[key] = {
                    "label": rule.category.label if rule.category else "Uncategorized",
                    "slug": key,
                    "rules": [],
                }
                order_by_category[key] = rule.category.order if rule.category else 9999

            subsection_order = rule.subsection_ref.order if rule.subsection_ref else 0
            number_label_parts = []
            if rule.category:
                number_label_parts.append(str(rule.category.order))
            if rule.subsection_ref:
                number_label_parts.append(str(rule.subsection_ref.order))
            number_label_parts.append(str(rule.display_order))
            number_label = ".".join(number_label_parts) if rule.category else None

            grouped[key]["rules"].append({
                "number_label": number_label,
                "title": rule.title,
                "url": rule.get_url(),
                "summary_short": rule.summary_short,
            })

        ordered_categories = sorted(grouped.values(), key=lambda c: order_by_category[c["slug"]])
        return ordered_categories