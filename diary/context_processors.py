from diary.models import Message, Notification


def unread_messages(request):
    if request.user.is_authenticated:
        return {
            'unread_messages_count': Message.objects.filter(recipient=request.user, is_read=False).count(),
            'unread_notifications_count': Notification.objects.filter(user=request.user, is_read=False).count(),
        }
    return {}
