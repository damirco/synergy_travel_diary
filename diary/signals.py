from django.db.models.signals import post_save, m2m_changed
from django.dispatch import receiver
from .models import Comment, Like, Message, Notification


@receiver(post_save, sender=Comment)
def comment_notification(sender, instance, created, **kwargs):
    if created and instance.user != instance.travel.user:
        Notification.objects.create(
            user=instance.travel.user,
            type='comment',
            from_user=instance.user,
            travel=instance.travel,
            text=instance.text[:100],
        )


@receiver(post_save, sender=Like)
def like_notification(sender, instance, created, **kwargs):
    if created and instance.user != instance.travel.user:
        Notification.objects.create(
            user=instance.travel.user,
            type='like',
            from_user=instance.user,
            travel=instance.travel,
        )


@receiver(post_save, sender=Message)
def message_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.recipient,
            type='message',
            from_user=instance.sender,
            text=instance.text[:100],
        )
