from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.models import User
from .models import Travel, TravelImage, Comment
from users.models import Profile


class ProfileEditForm(forms.ModelForm):
    bio = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Расскажите о себе...'
        })
    )

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Имя'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Фамилия'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and hasattr(self.instance, 'profile'):
            self.fields['bio'].initial = self.instance.profile.bio

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            profile, _ = Profile.objects.get_or_create(user=user)
            profile.bio = self.cleaned_data.get('bio', '')
            profile.save()
        return user


class UserPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['old_password'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Текущий пароль'
        })
        self.fields['new_password1'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Новый пароль'
        })
        self.fields['new_password2'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Подтверждение нового пароля'
        })


class TravelForm(forms.ModelForm):
    class Meta:
        model = Travel
        fields = [
            'title', 'description', 'location_name', 'latitude', 'longitude',
            'cultural_heritage', 'places_to_visit',
            'mobility_rating', 'safety_rating', 'population_rating', 'vegetation_rating'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название путешествия'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Описание путешествия'}),
            'location_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Город, страна'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'step': 'any', 'placeholder': '55.7558'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'step': 'any', 'placeholder': '37.6173'}),
            'cultural_heritage': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Опишите места культурного наследия'}),
            'places_to_visit': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Опишите интересные места'}),
            'mobility_rating': forms.Select(attrs={'class': 'form-select'}),
            'safety_rating': forms.Select(attrs={'class': 'form-select'}),
            'population_rating': forms.Select(attrs={'class': 'form-select'}),
            'vegetation_rating': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        choices = [(i, f"{'★' * i}{'☆' * (5 - i)}") for i in range(1, 6)]
        for field_name in ['mobility_rating', 'safety_rating', 'population_rating', 'vegetation_rating']:
            self.fields[field_name].choices = choices
        for field_name, field in self.fields.items():
            css_class = field.widget.attrs.get('class', '')
            if self.errors.get(field_name):
                field.widget.attrs['class'] = f'{css_class} is-invalid'.strip()


class TravelImageForm(forms.ModelForm):
    class Meta:
        model = TravelImage
        fields = ['image', 'caption']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'caption': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Подпись к фото'}),
        }


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control', 'placeholder': 'Email'
    }))

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Имя пользователя'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Пароль'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Подтверждение пароля'
        })


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Напишите комментарий...'
            }),
        }
