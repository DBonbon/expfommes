# src/main/pages/gov/decision_serializer.py
from rest_framework import serializers

from main.pages.gov.decision import DecisionPage
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.numbering import build_reference


class IssuingBodySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    code = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.get_url()


class PolicyRefSerializer(serializers.Serializer):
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


class AttachmentSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.file.url if obj.file else None


class DecisionPageSerializer(BasePageSerializer):
    decision_type_label = serializers.CharField(source="get_decision_type_display", read_only=True)
    issuing_body = serializers.SerializerMethodField()
    reference = serializers.SerializerMethodField()
    explains_policy = PolicyRefSerializer(read_only=True)
    superseded_by = DecisionRefSerializer(read_only=True)
    revoked_by = DecisionRefSerializer(read_only=True)
    attachments = AttachmentSerializer(read_only=True, many=True)

    class Meta:
        model = DecisionPage
        fields = [
            'decision_type', 'decision_type_label', 'issuing_body', 'number', 'reference', 'decision_date',
            'summary', 'public_notice',
            'decision_text',
            'source_url', 'attachments',
            'explains_policy',
            'status', 'effective_date', 'expiry_date',
            'superseded_by', 'revoked_by', 'status_note',
        ] + BasePageSerializer.Meta.fields

    def get_reference(self, obj):
        return build_reference(obj)

    def get_issuing_body(self, obj):
        body = obj.issuing_body
        if not body:
            return None
        return {"id": body.id, "title": body.title, "code": body.code, "url": body.get_url()}
