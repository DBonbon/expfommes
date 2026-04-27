# main/pages/topic_serializer.py
from rest_framework import serializers
from wagtail.rich_text import expand_db_html
from .base_serializer import BasePageSerializer
from . import TopicPage
from main.snippets.topic_graph import TopicRelationship, INVERSE_RELATIONS, SYMMETRIC_RELATIONS


class TopicNodeSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()

    class Meta:
        model = TopicPage
        fields = ['id', 'title', 'url']

    def get_url(self, obj):
        return obj.get_url()


class OutgoingRelationshipSerializer(serializers.ModelSerializer):
    to_topic = TopicNodeSerializer(read_only=True)
    scope = serializers.SerializerMethodField()

    class Meta:
        model = TopicRelationship
        fields = [
            'id', 'relation_type', 'to_topic',
            'confidence', 'scope', 'note', 'is_user_hypothesis',
        ]

    def get_scope(self, obj):
        if obj.scope:
            return {'id': obj.scope.id, 'name': obj.scope.name, 'domain': obj.scope.domain}
        return None


class IncomingRelationshipSerializer(serializers.ModelSerializer):
    from_topic = TopicNodeSerializer(read_only=True)
    relation_type = serializers.SerializerMethodField()
    scope = serializers.SerializerMethodField()

    class Meta:
        model = TopicRelationship
        fields = [
            'id', 'relation_type', 'from_topic',
            'confidence', 'scope', 'note', 'is_user_hypothesis',
        ]

    def get_relation_type(self, obj):
        return INVERSE_RELATIONS.get(obj.relation_type, obj.relation_type)

    def get_scope(self, obj):
        if obj.scope:
            return {'id': obj.scope.id, 'name': obj.scope.name, 'domain': obj.scope.domain}
        return None


class TopicPageSerializer(BasePageSerializer):
    summary = serializers.SerializerMethodField()
    group = serializers.SerializerMethodField()
    diagram = serializers.SerializerMethodField()
    outgoing = serializers.SerializerMethodField()
    incoming = serializers.SerializerMethodField()

    class Meta:
        model = TopicPage
        fields = [
            'summary', 'body', 'group',
            'diagram', 'outgoing', 'incoming',
        ] + BasePageSerializer.Meta.fields

    def get_summary(self, obj):
        if obj.summary:
            return expand_db_html(obj.summary)
        return ''

    def get_group(self, obj):
        if obj.group:
            return {'id': obj.group.id, 'name': obj.group.name, 'slug': obj.group.slug}
        return None

    def get_diagram(self, obj):
        if obj.diagram:
            return {
                'url': obj.diagram.file.url,
                'title': obj.diagram.title,
            }
        return None

    def get_outgoing(self, obj):
        qs = obj.outgoing_relationships.select_related(
            'to_topic', 'scope'
        ).all()
        return OutgoingRelationshipSerializer(qs, many=True).data

    def get_incoming(self, obj):
        qs = obj.incoming_relationships.select_related(
            'from_topic', 'scope'
        ).all()
        qs = qs.exclude(relation_type__in=SYMMETRIC_RELATIONS)
        return IncomingRelationshipSerializer(qs, many=True).data