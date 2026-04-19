from rest_framework import serializers
from .taxonomy import TaxonomyGroup, TaxonomyItem


class TaxonomyItemSerializer(serializers.ModelSerializer):
    hub_page_url = serializers.SerializerMethodField()

    class Meta:
        model = TaxonomyItem
        fields = ['id', 'name', 'slug', 'icon', 'description', 'color', 'hub_page_url']

    def get_hub_page_url(self, obj):
        if obj.hub_page:
            return obj.hub_page.get_url()
        return None


class TaxonomyGroupSerializer(serializers.ModelSerializer):
    items = TaxonomyItemSerializer(many=True, read_only=True)

    class Meta:
        model = TaxonomyGroup
        fields = ['id', 'name', 'slug', 'description', 'items']