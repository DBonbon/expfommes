# src/main/pages/gov/mandate_serializer.py
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.mandate import MandatePage
from main.pages.gov.numbering import build_reference


class MandatePageSerializer(BasePageSerializer):
    record_type = serializers.CharField()
    status = serializers.CharField()
    created_gov_unit = serializers.SerializerMethodField()
    legal_ref = serializers.SerializerMethodField()
    person = serializers.SerializerMethodField()
    governing_policy = serializers.SerializerMethodField()
    reference = serializers.SerializerMethodField()

    class Meta(BasePageSerializer.Meta):
        model = MandatePage
        fields = BasePageSerializer.Meta.fields + [
            "record_type", "status", "number", "reference",
            "created_gov_unit", "legal_ref",
            "person", "role_title", "start_date", "end_date", "governing_policy",
            "mandate_text",
        ]

    def get_reference(self, page):
        return build_reference(page)

    def get_created_gov_unit(self, page):
        unit = page.mandated_units.first()
        if not unit:
            return None
        return {"id": unit.id, "title": unit.title, "code": unit.code, "url": unit.get_url()}

    def get_legal_ref(self, page):
        if not page.legal_ref_id:
            return None
        ref = page.legal_ref
        return {"id": ref.id, "title": ref.title, "url": ref.get_url()}

    def get_person(self, page):
        if not page.person_id:
            return None
        return {"id": page.person.id, "name": str(page.person)}

    def get_governing_policy(self, page):
        if not page.governing_policy_id:
            return None
        pol = page.governing_policy
        return {"id": pol.id, "title": pol.title, "url": pol.get_url()}
