from rest_framework import serializers
from .models import ShortLink


class ShortLinkSerializer(serializers.ModelSerializer):
    short_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = ShortLink
        fields = ['original_url', 'short_url']

    def get_original_url(self, obj):
        request = self.context.get('request')
        short_path = obj.short_code
        return request.build_absolute_uri(f"/{short_path}")