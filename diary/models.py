from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Travel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='travels')
    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    location_name = models.CharField('Местоположение', max_length=200)
    latitude = models.DecimalField('Широта', max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField('Долгота', max_digits=9, decimal_places=6, null=True, blank=True)
    cultural_heritage = models.TextField('Места культурного наследия', blank=True)
    places_to_visit = models.TextField('Места для посещения', blank=True)
    mobility_rating = models.IntegerField(
        'Удобство передвижения',
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=3,
        null=True,
        blank=True
    )
    safety_rating = models.IntegerField(
        'Безопасность',
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=3,
        null=True,
        blank=True
    )
    population_rating = models.IntegerField(
        'Населённость',
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=3,
        null=True,
        blank=True
    )
    vegetation_rating = models.IntegerField(
        'Растительность',
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=3,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Путешествие'
        verbose_name_plural = 'Путешествия'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def average_rating(self):
        ratings = [
            self.mobility_rating,
            self.safety_rating,
            self.population_rating,
            self.vegetation_rating,
        ]
        valid = [r for r in ratings if r is not None]
        if not valid:
            return 0
        return sum(valid) / len(valid)


class TravelImage(models.Model):
    travel = models.ForeignKey(Travel, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField('Изображение', upload_to='travels/%Y/%m/%d/')
    caption = models.CharField('Подпись', max_length=200, blank=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Изображение'
        verbose_name_plural = 'Изображения'

    def __str__(self):
        return f"Image for {self.travel.title}"


class Comment(models.Model):
    travel = models.ForeignKey(Travel, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField('Комментарий')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username}: {self.text[:50]}"


class Like(models.Model):
    travel = models.ForeignKey(Travel, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Лайк'
        verbose_name_plural = 'Лайки'
        unique_together = ('travel', 'user')

    def __str__(self):
        return f"{self.user.username} likes {self.travel.title}"


class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    text = models.TextField('Сообщение')
    is_read = models.BooleanField('Прочитано', default=False)
    created_at = models.DateTimeField('Дата отправки', auto_now_add=True)

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.sender.username} -> {self.recipient.username}: {self.text[:50]}"


class Notification(models.Model):
    TYPE_CHOICES = [
        ('like', 'Лайк'),
        ('comment', 'Комментарий'),
        ('message', 'Сообщение'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField('Тип', max_length=20, choices=TYPE_CHOICES)
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications_from')
    travel = models.ForeignKey(Travel, on_delete=models.CASCADE, null=True, blank=True, related_name='notifications')
    text = models.TextField('Текст', blank=True)
    is_read = models.BooleanField('Прочитано', default=False)
    created_at = models.DateTimeField('Дата', auto_now_add=True)

    class Meta:
        verbose_name = 'Уведомление'
        verbose_name_plural = 'Уведомления'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username}: {self.get_type_display()} from {self.from_user.username}"
