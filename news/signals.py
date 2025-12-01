from django.db.models.signals import m2m_changed, post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Post
from .tasks import send_new_post_notification

@receiver(m2m_changed, sender=Post.categories.through)
def notify_subscribers(sender, instance, action, **kwargs):
    if action == "post_add":
        send_new_post_notification.delay(instance.id)

@receiver(post_save, sender=Post)
def clear_cache_on_save(sender, instance, **kwargs):
    key = f'post-{instance.pk}'
    cache.delete(key)


@receiver(post_delete, sender=Post)
def clear_cache_on_delete(sender, instance, **kwargs):
    key = f'post-{instance.pk}'
    cache.delete(key)
