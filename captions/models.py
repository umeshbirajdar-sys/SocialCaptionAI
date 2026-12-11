
from django.db import models


class Caption(models.Model):

    PLATFORM_CHOICES = [
        ('Instagram', 'Instagram'),
        ('Facebook', 'Facebook'),
        ('LinkedIn', 'LinkedIn'),
    ]

    TONE_CHOICES = [
        ('Creative', 'Creative'),
        ('Professional', 'Professional'),
        ('Funny', 'Funny'),
    ]

    prompt = models.TextField()

    image = models.ImageField(
    upload_to='caption_images/',
    blank=True,
    null=True
)

    platform = models.CharField(
        max_length=50,
        choices=PLATFORM_CHOICES
    )

    tone = models.CharField(
        max_length=50,
        choices=TONE_CHOICES
    )

    generated_caption = models.TextField()

    hashtags = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.prompt

