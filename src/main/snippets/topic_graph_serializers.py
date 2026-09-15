# src/main/snippets/topic_graph_serializers.py
# main/snippets/topic_graph_serializers.py
from rest_framework import serializers
from main.snippets.topic_graph import TopicRelationship, RelationshipScope


class RelationshipScopeSerializer(serializers.ModelSerializer):
    class Meta:
        model = RelationshipScope
        fields = ['id', 'name', 'domain']


class TopicRelationshipSerializer(serializers.ModelSerializer):
    from_topic_title = serializers.CharField(source='from_topic.title', read_only=True)
    from_topic_url = serializers.SerializerMethodField()
    to_topic_title = serializers.CharField(source='to_topic.title', read_only=True)
    to_topic_url = serializers.SerializerMethodField()
    scope = RelationshipScopeSerializer(read_only=True)

    class Meta:
        model = TopicRelationship
        fields = [
            'id', 'relation_type',
            'from_topic', 'from_topic_title', 'from_topic_url',
            'to_topic', 'to_topic_title', 'to_topic_url',
            'confidence', 'scope', 'note', 'is_user_hypothesis',
        ]

    def get_from_topic_url(self, obj):
        return obj.from_topic.get_url()

    def get_to_topic_url(self, obj):
        return obj.to_topic.get_url()