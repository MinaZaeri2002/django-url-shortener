from django.shortcuts import redirect
from rest_framework.generics import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ShortLink
from .serializers import ShortLinkSerializer

import string
import random


def random_string(length=10):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


class ShortLinkView(APIView):
    def get(self, request, short_code):
        shortlink = get_object_or_404(ShortLink, short_code=short_code)
        shortlink.click_count += 1
        shortlink.save()
        return Response({'original_url': shortlink.original_url})

    def post(self, request):
        serializer = ShortLinkSerializer(data=request.data)
        if serializer.is_valid():
            code = random_string()
            while ShortLink.objects.filter(short_code=code).exists():
                code = random_string()
            shortlink = serializer.save(short_code=code)
            return Response(ShortLinkSerializer(shortlink, context={'request': request}).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


