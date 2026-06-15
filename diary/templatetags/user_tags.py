from django import template

register = template.Library()


@register.simple_tag
def user_display_name(user):
    full_name = user.get_full_name()
    return full_name if full_name else user.username


@register.inclusion_tag('diary/user_link.html')
def user_link(user):
    full_name = user.get_full_name()
    return {
        'user': user,
        'display_name': full_name if full_name else user.username,
        'show_username': bool(full_name),
    }
