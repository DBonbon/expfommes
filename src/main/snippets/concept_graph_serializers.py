from rest_framework import serializers
from main.snippets.concept_graph import ConceptRelationship, RelationshipScope

class RelationshipScopeSerializer(serializers.ModelSerializer):
    class Meta:
        model = RelationshipScope
        fields = ['id', 'name', 'domain']

class ConceptRelationshipSerializer(serializers.ModelSerializer):
    from_concept_title = serializers.CharField(source='from_concept.title', read_only=True)
    from_concept_url = serializers.SerializerMethodField()
    to_concept_title = serializers.CharField(source='to_concept.title', read_only=True)
    to_concept_url = serializers.SerializerMethodField()
    scope = RelationshipScopeSerializer(read_only=True)

    class Meta:
        model = ConceptRelationship
        fields = [
            'id', 'relation_type',
            'from_concept', 'from_concept_title', 'from_concept_url',
            'to_concept', 'to_concept_title', 'to_concept_url',
            'confidence', 'scope', 'note', 'is_user_hypothesis',
        ]

    def get_from_concept_url(self, obj):
        return obj.from_concept.get_url()

    def get_to_concept_url(self, obj):
        return obj.to_concept.get_url()