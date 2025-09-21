from django.utils.text import slugify;
from django.db.models.signals import pre_save;
from django.dispatch import receiver;
from .models import Book



@receiver(pre_save, sender=Book)
def generate_book_slug(sender, instance, **kwargs):
    if not instance.slug:
        # Combine title + ISBN to ensure uniqueness
        instance.slug = f"{slugify(instance.title)}-{instance.isbn}"

