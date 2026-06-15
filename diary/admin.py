from django.contrib import admin
from .models import Travel, TravelImage, Comment, Like, Message, Notification


class TravelImageInline(admin.TabularInline):
    model = TravelImage
    extra = 1
    fields = ['image', 'caption']


@admin.register(Travel)
class TravelAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'location_name', 'created_at']
    list_filter = ['created_at', 'user']
    search_fields = ['title', 'description', 'location_name']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [TravelImageInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('user', 'title', 'description')
        }),
        ('Местоположение', {
            'fields': ('location_name', 'latitude', 'longitude')
        }),
        ('Детали', {
            'fields': ('cultural_heritage', 'places_to_visit')
        }),
        ('Оценки', {
            'classes': ('collapse',),
            'fields': ('mobility_rating', 'safety_rating', 'population_rating', 'vegetation_rating')
        }),
        ('Мета', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(TravelImage)
class TravelImageAdmin(admin.ModelAdmin):
    list_display = ['travel', 'caption', 'created_at']
    list_filter = ['created_at']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'travel', 'text', 'created_at']
    list_filter = ['created_at', 'user']
    search_fields = ['text']
    readonly_fields = ['created_at']


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'travel', 'created_at']
    list_filter = ['created_at']
    readonly_fields = ['created_at']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'recipient', 'text', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['text']
    readonly_fields = ['created_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'type', 'from_user', 'travel', 'is_read', 'created_at']
    list_filter = ['type', 'is_read', 'created_at']
    readonly_fields = ['created_at']
