from django.db import models


class ShortLink(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=10, unique=True)
    click_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def increment_click(self):
        self.click_count += 1
        self.save()