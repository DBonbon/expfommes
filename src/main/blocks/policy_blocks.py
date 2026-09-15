# src/main/blocks/policy_blocks.py
from wagtail import blocks

class CrossLinkBlock(blocks.StructBlock):
    rule = blocks.PageChooserBlock(page_type="main.PolicyPage")
    relation_type = blocks.ChoiceBlock(choices=[
        ("related", "Related"),
        ("overlaps", "Overlaps"),
        ("depends_on", "Depends on"),
        ("triggers", "Triggers"),
    ])

    class Meta:
        icon = "link"
        label = "Cross Link"


class RuleExampleBlock(blocks.StructBlock):
    text = blocks.TextBlock()
    is_violation = blocks.BooleanBlock(required=False, default=False, help_text="Check if this is a 'don't' example")

    class Meta:
        icon = "help"
        label = "Example"


class PublicCommentPeriodBlock(blocks.StructBlock):
    start_date = blocks.DateBlock(required=False)
    end_date = blocks.DateBlock(required=False)
    status = blocks.ChoiceBlock(required=False, choices=[
        ("scheduled", "Scheduled"),
        ("open", "Open"),
        ("closed", "Closed"),
    ])

    class Meta:
        icon = "date"
        label = "Public Comment Period"
        form_classname = "collapsible collapsed"