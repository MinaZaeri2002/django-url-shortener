from django.urls import path
from .views import ShortLinkView

urlpatterns = [
    path('r/<str:short_code>/', ShortLinkView.as_view(), name='redirect-short-url'),
    path('api/shorten/', ShortLinkView.as_view(), name='shorten-url'),
]