from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from .models import Travel, TravelImage, Comment, Like, Message, Notification
from .forms import TravelForm, TravelImageForm, RegistrationForm, ProfileEditForm, UserPasswordChangeForm, CommentForm


def home(request):
    travels = Travel.objects.all()[:12]
    return render(request, 'diary/home.html', {'travels': travels})


def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Добро пожаловать!')
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'diary/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Вы вошли в систему!')
            return redirect('home')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    return render(request, 'diary/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('home')


@login_required
def travel_create(request):
    if request.method == 'POST':
        form = TravelForm(request.POST)
        if form.is_valid():
            travel = form.save(commit=False)
            travel.user = request.user
            travel.save()
            files = request.FILES.getlist('images')
            captions = request.POST.getlist('image_captions')
            for i, f in enumerate(files):
                caption = captions[i] if i < len(captions) else ''
                TravelImage.objects.create(travel=travel, image=f, caption=caption)
            messages.success(request, f'Путешествие создано! Загружено фото: {len(files)}')
            return redirect('travel_detail', pk=travel.pk)
    else:
        form = TravelForm()
    return render(request, 'diary/travel_form.html', {'form': form, 'action': 'Создать'})


@login_required
def travel_edit(request, pk):
    travel = get_object_or_404(Travel, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TravelForm(request.POST, instance=travel)
        if form.is_valid():
            form.save()
            if 'delete_images' in request.POST:
                for image_pk in request.POST.getlist('delete_images'):
                    try:
                        img = TravelImage.objects.get(pk=image_pk, travel=travel)
                        img.delete()
                    except TravelImage.DoesNotExist:
                        pass
            files = request.FILES.getlist('images')
            captions = request.POST.getlist('image_captions')
            for i, f in enumerate(files):
                caption = captions[i] if i < len(captions) else ''
                TravelImage.objects.create(travel=travel, image=f, caption=caption)
            messages.success(request, 'Путешествие обновлено!')
            return redirect('travel_detail', pk=travel.pk)
    else:
        form = TravelForm(instance=travel)
    images = travel.images.all()
    return render(request, 'diary/travel_form.html', {
        'form': form, 'action': 'Редактировать', 'travel': travel, 'images': images
    })


@login_required
def travel_delete(request, pk):
    travel = get_object_or_404(Travel, pk=pk, user=request.user)
    if request.method == 'POST':
        travel.delete()
        messages.success(request, 'Путешествие удалено!')
        return redirect('my_travels')
    return render(request, 'diary/travel_confirm_delete.html', {'travel': travel})


def travel_detail(request, pk):
    travel = get_object_or_404(Travel, pk=pk)
    images = travel.images.all()
    comments = travel.comments.all()
    comment_form = CommentForm()
    is_liked = False
    if request.user.is_authenticated:
        is_liked = Like.objects.filter(travel=travel, user=request.user).exists()
    like_count = travel.likes.count()
    if request.method == 'POST' and request.user.is_authenticated:
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.travel = travel
            comment.user = request.user
            comment.save()
            messages.success(request, 'Комментарий добавлен!')
            return redirect('travel_detail', pk=travel.pk)
    return render(request, 'diary/travel_detail.html', {
        'travel': travel, 'images': images,
        'comments': comments, 'comment_form': comment_form,
        'is_liked': is_liked, 'like_count': like_count,
    })


def travel_list(request):
    query = request.GET.get('q')
    travels = Travel.objects.all()
    if query:
        travels = travels.filter(
            Q(title__icontains=query) |
            Q(location_name__icontains=query) |
            Q(description__icontains=query)
        )
    return render(request, 'diary/travel_list.html', {'travels': travels, 'query': query})


def user_travels(request, username):
    user = get_object_or_404(User, username=username)
    travels = Travel.objects.filter(user=user)
    return render(request, 'diary/user_travels.html', {'profile_user': user, 'travels': travels})


def user_profile(request, username):
    user = get_object_or_404(User, username=username)
    travels = Travel.objects.filter(user=user)
    return render(request, 'diary/user_profile.html', {'profile_user': user, 'travels': travels})


@login_required
def my_travels(request):
    travels = Travel.objects.filter(user=request.user)
    return render(request, 'diary/my_travels.html', {'travels': travels})


@login_required
def travel_add_image(request, pk):
    travel = get_object_or_404(Travel, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TravelImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.save(commit=False)
            image.travel = travel
            image.save()
            messages.success(request, 'Изображение добавлено!')
            return redirect('travel_detail', pk=travel.pk)
    else:
        form = TravelImageForm()
    return render(request, 'diary/travel_add_image.html', {'form': form, 'travel': travel})


@login_required
def travel_add_image_inline(request, pk):
    travel = get_object_or_404(Travel, pk=pk, user=request.user)
    if request.method == 'POST' and request.FILES.get('image'):
        image = TravelImage.objects.create(
            travel=travel,
            image=request.FILES['image'],
            caption=request.POST.get('caption', '')
        )
        messages.success(request, 'Фото добавлено!')
    return redirect('travel_detail', pk=travel.pk)


@login_required
def travel_delete_image(request, pk, image_pk):
    travel = get_object_or_404(Travel, pk=pk, user=request.user)
    image = get_object_or_404(TravelImage, pk=image_pk, travel=travel)
    if request.method == 'POST':
        image.delete()
        messages.success(request, 'Изображение удалено!')
    return redirect('travel_detail', pk=travel.pk)


@login_required
def comment_delete(request, pk, comment_pk):
    travel = get_object_or_404(Travel, pk=pk)
    comment = get_object_or_404(Comment, pk=comment_pk, travel=travel)
    if request.user == comment.user or request.user == travel.user:
        if request.method == 'POST':
            comment.delete()
            messages.success(request, 'Комментарий удалён!')
    return redirect('travel_detail', pk=travel.pk)


@login_required
def travel_like(request, pk):
    if request.method == 'POST':
        travel = get_object_or_404(Travel, pk=pk)
        like, created = Like.objects.get_or_create(travel=travel, user=request.user)
        if not created:
            like.delete()
    return redirect('travel_detail', pk=pk)


@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль обновлён!')
            return redirect('profile_edit')
    else:
        form = ProfileEditForm(instance=request.user)
    return render(request, 'diary/profile_edit.html', {'form': form})


@login_required
def password_change(request):
    if request.method == 'POST':
        form = UserPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Пароль изменён!')
            return redirect('profile_edit')
    else:
        form = UserPasswordChangeForm(request.user)
    return render(request, 'diary/password_change.html', {'form': form})


@login_required
def inbox(request):
    messages_list = Message.objects.filter(recipient=request.user)
    unread_count = messages_list.filter(is_read=False).count()
    users_with_messages = []
    seen = set()
    for msg in messages_list:
        other = msg.sender
        if other.pk not in seen:
            seen.add(other.pk)
            users_with_messages.append({
                'user': other,
                'last_message': msg,
                'unread': messages_list.filter(sender=other, is_read=False).count(),
            })
    return render(request, 'diary/inbox.html', {
        'conversations': users_with_messages,
        'unread_count': unread_count,
    })


@login_required
def sent_messages(request):
    messages_list = Message.objects.filter(sender=request.user)
    users_with_messages = []
    seen = set()
    for msg in messages_list:
        other = msg.recipient
        if other.pk not in seen:
            seen.add(other.pk)
            users_with_messages.append({
                'user': other,
                'last_message': msg,
            })
    return render(request, 'diary/sent.html', {'conversations': users_with_messages})


@login_required
def conversation(request, username):
    other_user = get_object_or_404(User, username=username)
    Message.objects.filter(
        sender=other_user, recipient=request.user, is_read=False
    ).update(is_read=True)
    chat = Message.objects.filter(
        Q(sender=request.user, recipient=other_user) |
        Q(sender=other_user, recipient=request.user)
    )
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        if text:
            Message.objects.create(
                sender=request.user, recipient=other_user, text=text
            )
            return redirect('conversation', username=username)
    return render(request, 'diary/conversation.html', {
        'other_user': other_user,
        'messages': chat,
    })


@login_required
def send_message(request, username):
    recipient = get_object_or_404(User, username=username)
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        if text:
            Message.objects.create(
                sender=request.user, recipient=recipient, text=text
            )
            messages.success(request, 'Сообщение отправлено!')
    return redirect('conversation', username=username)


@login_required
def message_delete(request, message_pk):
    msg = get_object_or_404(Message, pk=message_pk)
    if request.user in (msg.sender, msg.recipient):
        if request.method == 'POST':
            other = msg.recipient if request.user == msg.sender else msg.sender
            msg.delete()
            return redirect('conversation', username=other.username)
    return redirect('inbox')


@login_required
def notifications(request):
    notifs = Notification.objects.filter(user=request.user)
    notifs.update(is_read=True)
    return render(request, 'diary/notifications.html', {'notifications': notifs})


@login_required
def notification_redirect(request, pk):
    notif = get_object_or_404(Notification, pk=pk, user=request.user)
    notif.is_read = True
    notif.save()
    if notif.type == 'message':
        return redirect('conversation', username=notif.from_user.username)
    elif notif.travel:
        return redirect('travel_detail', pk=notif.travel.pk)
    return redirect('home')
