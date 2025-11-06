# src/main/blocks/blocks_app.py
"""
Interactive Application Blocks for FendApp Pages
Separated from main blocks.py to keep organization clean and focused.
"""

# ============================================================================
# DJANGO & WAGTAIL IMPORTS
# ============================================================================
from django.conf import settings
from django.core.exceptions import ValidationError

from wagtail.blocks import (
    BooleanBlock,
    CharBlock,
    ChoiceBlock,
    IntegerBlock,
    ListBlock,
    RichTextBlock,
    StreamBlock,
    StructBlock,
    TextBlock,
)

# ============================================================================
# IMPORT REUSABLE CUSTOM BLOCKS FROM blocks.py
# ============================================================================
from main.blocks.blocks import (
    CustomImageChooserBlock,  # For images with responsive srcsets
    CustomRichTextBlock,       # For rich text with HTML expansion
    CTABlock,                  # For call-to-action links
    IconBlock,                 # For icon selection (if needed later)
)

# ============================================================================
# INTERACTIVE APP BLOCKS (FendApp)
# ============================================================================

class ChoiceOptionBlock(StructBlock):
    """Single choice option for multiple choice quizzes"""
    option_text = CharBlock(
        required=True,
        max_length=200,
        help_text="Choice text"
    )
    option_image = CustomImageChooserBlock(
        required=False,
        help_text="Optional image for this choice"
    )
    score_value = IntegerBlock(
        required=False,
        default=1,
        help_text="Points awarded if this option is selected"
    )
    
    class Meta:
        icon = "radio-empty"
        label = "Choice Option"


# ============================================================================
# ANSWER TYPE BLOCKS (SIMPLIFIED)
# ============================================================================

class BooleanAnswerSettingsBlock(StructBlock):
    """Settings for Boolean answer type - admin enters the two option labels"""
    option_a = CharBlock(
        required=True,
        max_length=50,
        default="Yes",
        help_text="First option (e.g., 'Yes', 'True', 'Boy', 'Masculine')"
    )
    option_b = CharBlock(
        required=True,
        max_length=50,
        default="No",
        help_text="Second option (e.g., 'No', 'False', 'Girl', 'Feminine')"
    )
    
    class Meta:
        icon = "tick"
        label = "Boolean Options"


class ScaleAnswerSettingsBlock(StructBlock):
    """Settings for Scale answer type (1-5)"""
    scale_label_low = CharBlock(
        required=False,
        max_length=100,
        default="Strongly Disagree",
        help_text="Label for value 1 (lowest)"
    )
    scale_label_high = CharBlock(
        required=False,
        max_length=100,
        default="Strongly Agree",
        help_text="Label for value 5 (highest)"
    )
    
    class Meta:
        icon = "bars"
        label = "Scale Labels (1-5)"


class DualScaleAnswerSettingsBlock(StructBlock):
    """Settings for Dual Scale - two opposing 1-5 scales"""
    left_label = CharBlock(
        required=True,
        max_length=100,
        default="Masculine",
        help_text="Label for left scale (e.g., 'Masculine', 'Feminine traits')"
    )
    right_label = CharBlock(
        required=True,
        max_length=100,
        default="Feminine",
        help_text="Label for right scale (e.g., 'Feminine', 'Masculine traits')"
    )
    
    class Meta:
        icon = "horizontalrule"
        label = "Dual Scale Labels (Two 1-5 scales)"


class MultipleChoiceAnswerSettingsBlock(StructBlock):
    """Settings for Multiple Choice answer type"""
    choices = ListBlock(
        ChoiceOptionBlock(),
        required=False,
        help_text="Add 2-6 choice options (ONLY if quiz_answer_type = 'multiple_choice')"
    )
    allow_multiple_selection = BooleanBlock(
        required=False,
        default=False,
        help_text="Allow users to select multiple options?"
    )
    
    class Meta:
        icon = "list-ul"
        label = "Multiple Choice Options"


# ============================================================================
# MAIN QUIZ BLOCK
# ============================================================================


class QuizBlock(StructBlock):
    """Complete quiz configuration - simplified version"""
    
    # Quiz metadata
    quiz_title = CharBlock(
        required=True,
        max_length=200,
        help_text="Main quiz title (e.g., 'Gender Bias Awareness Quiz')"
    )
    quiz_description = TextBlock(
        required=False,
        help_text="Brief description shown before quiz starts"
    )
    instructions = CharBlock(
        required=False,
        max_length=300,
        default="Select the option that feels most adequate to you",
        help_text="Instructions shown to users"
    )
    
    # Answer type (applies to ALL questions in this quiz)
    quiz_answer_type = ChoiceBlock(
        choices=[
            ('boolean', 'Boolean (Two options: Yes/No, True/False, etc.)'),
            ('scale', 'Scale (1-5 rating)'),
            ('dual_scale', 'Dual Scale (Two opposing 1-5 scales)'),
            ('multiple_choice', 'Multiple Choice (Custom options)'),
        ],
        help_text="Choose the answer type for this quiz (applies to all questions)"
    )
    
    # Conditional settings blocks (only fill the one matching your quiz_answer_type)
    boolean_settings = BooleanAnswerSettingsBlock(
        required=False, 
        help_text="⚠️ ONLY fill this if quiz_answer_type = 'boolean'"
    )
    scale_settings = ScaleAnswerSettingsBlock(
        required=False, 
        help_text="⚠️ ONLY fill this if quiz_answer_type = 'scale'"
    )
    dual_scale_settings = DualScaleAnswerSettingsBlock(
        required=False, 
        help_text="⚠️ ONLY fill this if quiz_answer_type = 'dual_scale'"
    )
    multiple_choice_settings = MultipleChoiceAnswerSettingsBlock(
        required=False,
        help_text="⚠️ ONLY fill this if quiz_answer_type = 'multiple_choice'"
    )
    
    # Questions list - SIMPLE: just text and optional image
    questions = ListBlock(
        StructBlock([
            ('question_text', CharBlock(max_length=500, help_text="Question text")),
            ('question_image', CustomImageChooserBlock(
                required=False, 
                help_text="Optional image for this question"
            )),
        ]),
        min_num=1,
        help_text="Add your quiz questions (answer format is determined by quiz_answer_type above)"
    )
    
    # Scoring & Results
    show_score = BooleanBlock(
        required=False,
        default=True,
        help_text="Show numerical score to user at the end?"
    )
    
    # Result messages based on score ranges
    result_low = TextBlock(
        required=False,
        help_text="Message for low scores (0-33%)"
    )
    result_medium = TextBlock(
        required=False,
        help_text="Message for medium scores (34-66%)"
    )
    result_high = TextBlock(
        required=False,
        help_text="Message for high scores (67-100%)"
    )
    
    # Optional: Collect user info (NOT required initially)
    collect_user_name = BooleanBlock(
        required=False,
        default=False,
        help_text="Ask for user's name before starting? (for future analytics)"
    )
    
    class Meta:
        icon = "form"
        label = "Interactive Quiz"
        form_classname = "collapsible collapsed"


# ============================================================================
# FENDAPP STREAMBLOCK
# ============================================================================

class FendAppStreamBlock(StreamBlock):
    """StreamBlock for FendApp pages - interactive applications only"""
    quiz = QuizBlock()
    
    # Future blocks will go here:
    # word_cloud = WordCloudBlock()
    # calculator = CalculatorBlock()
    # image_generator = ImageGeneratorBlock()
    
    class Meta:
        block_counts = {
            'quiz': {'max_num': 1},  # One quiz per page for now
        }


# ============================================================================
# EXPORT ALL BLOCKS
# ============================================================================
__all__ = [
    'ChoiceOptionBlock',
    'BooleanAnswerSettingsBlock',
    'ScaleAnswerSettingsBlock',
    'DualScaleAnswerSettingsBlock',
    'MultipleChoiceAnswerSettingsBlock',
    'QuizBlock',
    'FendAppStreamBlock',
]