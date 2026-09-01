from rest_framework import serializers

from main.pages.gov.decision import DecisionPage
from main.pages.base_serializer import BasePageSerializer
from main.snippets.decision_rule_relationship import DecisionRuleRelationship


class IssuingBodySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    code = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.get_url()


class RuleRefSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.get_url()


class DecisionRefSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.get_url()


class AffectedRuleSerializer(serializers.ModelSerializer):
    rule = RuleRefSerializer(read_only=True)

    class Meta:
        model = DecisionRuleRelationship
        fields = ['id', 'relationship_type', 'rule', 'note']


class AttachmentSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.file.url if obj.file else None


class DecisionPageSerializer(BasePageSerializer):
    issuing_body = IssuingBodySerializer(read_only=True)
    authority_refs = RuleRefSerializer(read_only=True, many=True)
    affected_rules = serializers.SerializerMethodField()
    superseded_by = DecisionRefSerializer(read_only=True)
    revoked_by = DecisionRefSerializer(read_only=True)
    attachments = AttachmentSerializer(read_only=True, many=True)

    class Meta:
        model = DecisionPage
        fields = [
            'decision_type', 'issuing_body', 'decision_date',
            'summary', 'public_notice',
            'decision_text', 'reasons', 'alternatives_considered', 'objections_or_conflicts',
            'decision_method', 'process_note', 'source_url', 'attachments',
            'authority_refs', 'affected_rules',
            'status', 'effective_date', 'expiry_date',
            'superseded_by', 'revoked_by', 'status_note',
            'implementation_status', 'implementation_note',
            'implementation_due_date', 'implementation_completed_date',
        ] + BasePageSerializer.Meta.fields

    def get_affected_rules(self, obj):
        qs = obj.affected_rules.select_related('rule').all()
        return AffectedRuleSerializer(qs, many=True).data