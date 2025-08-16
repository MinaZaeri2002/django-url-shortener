from django.urls import path
from .views import ShortLinkView

urlpatterns = [
    path('api/shorten/', ShortLinkView.as_view(), name='shorten-url'),
]