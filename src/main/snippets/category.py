# src/main/snippets/category.py
from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel
from wagtail.snippets.models import register_snippet
from django_extensions.db.fields import AutoSlugField
from rest_framework import serializers


@register_snippet
class Category(models.Model):
    name = models.CharField(max_length=255, help_text="The category name")
    slug = AutoSlugField(populate_from="name", editable=True)

    panels = [FieldPanel("name")]

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name', 'slug']
