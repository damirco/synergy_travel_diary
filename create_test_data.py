"""
Скрипт для создания тестовых данных для приложения "Дневник Путешествий".

Использование:
    python create_test_data.py

Модели: User, Profile, Travel, TravelImage, Comment, Like, Message
"""

import os
import sys
import django
import io
import random

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_diary.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from users.models import Profile
from diary.models import Travel, TravelImage, Comment, Like, Message

print("=" * 60)
print("Создание тестовых данных")
print("=" * 60)

# ─── 1. Пользователи ─────────────────────────────────────────────
print("\n1. Создание пользователей...")

system_user_data = {
    'username': 'travel',
    'password': 'travel',
    'email': 'travel@example.com',
    'first_name': 'Путешественник',
    'last_name': 'Основной',
    'bio': 'Системный пользователь для демонстрации проекта.',
}

test_users_data = [
    {'username': 'alex_explorer', 'email': 'alex@example.com', 'first_name': 'Алексей', 'last_name': 'Иванов',
     'bio': 'Обожаю горы и походы. Побывал на Алтае, Камчатке и Байкале.'},
    {'username': 'maria_wanderer', 'email': 'maria@example.com', 'first_name': 'Мария', 'last_name': 'Петрова',
     'bio': 'Фотограф-путешественник. Ловлю моменты в каждой поездке.'},
    {'username': 'dmitry_trekker', 'email': 'dmitry@example.com', 'first_name': 'Дмитрий', 'last_name': 'Сидоров',
     'bio': 'Треккинг — мой стиль жизни. 50+ маршрутов по России.'},
    {'username': 'elena_voyager', 'email': 'elena@example.com', 'first_name': 'Елена', 'last_name': 'Козлова',
     'bio': 'Люблю исторические города и музеи.'},
    {'username': 'sergey_pilgrim', 'email': 'sergey@example.com', 'first_name': 'Сергей', 'last_name': 'Новиков',
     'bio': 'Паломник. Побывал в 30+ монастырях России.'},
    {'username': 'anna_traveler', 'email': 'anna@example.com', 'first_name': 'Анна', 'last_name': 'Морозова',
     'bio': 'Делаю путешествия доступными. Бюджетные поездки — моя тема.'},
    {'username': 'pavel_adventurer', 'email': 'pavel@example.com', 'first_name': 'Павел', 'last_name': 'Волков',
     'bio': 'Экстремальный туризм. Рафтинг, скалолазание, дайвинг.'},
    {'username': 'olga_nomad', 'email': 'olga@example.com', 'first_name': 'Ольга', 'last_name': 'Лебедева',
     'bio': 'Живу в дороге. Удалённая работа + путешествия.'},
    {'username': 'nikolay_backpacker', 'email': 'nikolay@example.com', 'first_name': 'Николай', 'last_name': 'Соколов',
     'bio': 'Рюкзак и палатка — весь мой багаж для путешествий.'},
    {'username': 'irina_explorer', 'email': 'irina@example.com', 'first_name': 'Ирина', 'last_name': 'Михайлова',
     'bio': 'Ищу уникальные места и дикую природу.'},
    {'username': 'andrey_wanderlust', 'email': 'andrey@example.com', 'first_name': 'Андрей', 'last_name': 'Попов',
     'bio': 'Автопутешествия по России на внедорожнике.'},
    {'username': 'julia_roamer', 'email': 'julia@example.com', 'first_name': 'Юлия', 'last_name': 'Васильева',
     'bio': 'Блогер о путешествиях. Делюсь маршрутами и лайфхаками.'},
    {'username': 'maxim_trekker', 'email': 'maxim@example.com', 'first_name': 'Максим', 'last_name': 'Зайцев',
     'bio': 'Альпинист. Покорил 10 пиков выше 4000м.'},
    {'username': 'natalia_globe', 'email': 'natalia@example.com', 'first_name': 'Наталья', 'last_name': 'Белова',
     'bio': 'Географ по образованию, путешественник по призванию.'},
    {'username': 'vadim_explorer', 'email': 'vadim@example.com', 'first_name': 'Вадим', 'last_name': 'Юдин',
     'bio': 'Историк-краевед. Изучаю культуру регионов России.'},
]

users = []

# Системный пользователь
sd = system_user_data
if not User.objects.filter(username=sd['username']).exists():
    u = User.objects.create_user(
        username=sd['username'], password=sd['password'],
        email=sd['email'], first_name=sd['first_name'], last_name=sd['last_name']
    )
    Profile.objects.get_or_create(user=u, defaults={'bio': sd['bio']})
    print(f"   + {u.username}")
else:
    u = User.objects.get(username=sd['username'])
    Profile.objects.get_or_create(user=u, defaults={'bio': sd['bio']})
    print(f"   = {u.username}")
users.append(u)

# 15 тестовых пользователей
for ud in test_users_data:
    if not User.objects.filter(username=ud['username']).exists():
        u = User.objects.create_user(
            username=ud['username'], password='travel',
            email=ud['email'], first_name=ud['first_name'], last_name=ud['last_name']
        )
        Profile.objects.get_or_create(user=u, defaults={'bio': ud['bio']})
        print(f"   + {u.username}")
    else:
        u = User.objects.get(username=ud['username'])
        Profile.objects.get_or_create(user=u, defaults={'bio': ud['bio']})
        print(f"   = {u.username}")
    users.append(u)

# ─── 2. Путешествия ──────────────────────────────────────────────
print("\n2. Создание путешествий...")

travels_data = [
    {'user': users[0], 'title': 'Москва — сердце России',
     'description': 'Невероятное путешествие по древней столице. Красная площадь, Кремль, Большой театр — каждое место пропитано историей. Прогулки по Арбату и паркам оставляют незабываемые впечатления.',
     'location_name': 'Москва, Россия', 'latitude': 55.7558, 'longitude': 37.6173,
     'cultural_heritage': 'Красная площадь\nКремль\nБольшой театр\nТретьяковская галерея',
     'places_to_visit': 'Парк Горького\nВДНХ\nАрбат\nКитай-город',
     'mobility_rating': 5, 'safety_rating': 4, 'population_rating': 5, 'vegetation_rating': 3},
    {'user': users[1], 'title': 'Санкт-Петербург — Северная Венеция',
     'description': 'Город белых ночей и великолепной архитектуры. Эрмитаж, Петергоф, разводные мосты — это место, где история встречается с современностью.',
     'location_name': 'Санкт-Петербург, Россия', 'latitude': 59.9343, 'longitude': 30.3351,
     'cultural_heritage': 'Эрмитаж\nИсаакиевский собор\nПетергоф\nПавловск',
     'places_to_visit': 'Невский проспект\nКунсткамера\nРусский музей\nПетропавловская крепость',
     'mobility_rating': 4, 'safety_rating': 4, 'population_rating': 4, 'vegetation_rating': 4},
    {'user': users[2], 'title': 'Камчатка — край огня и льда',
     'description': 'Дикая природа, вулканы, гейзеры и медведи. Камчатка — одно из самых уникальных мест на планете, где можно увидеть мощь земной коры.',
     'location_name': 'Камчатский край, Россия', 'latitude': 56.0132, 'longitude': 159.6500,
     'cultural_heritage': 'Долина Гейзеров\nКлючи жемчужные\nВулкан Ключевская Сопка',
     'places_to_visit': 'Паратунка\nЕлизово\nНачика\nАвачинская бухта',
     'mobility_rating': 2, 'safety_rating': 3, 'population_rating': 1, 'vegetation_rating': 5},
    {'user': users[3], 'title': 'Крым — жемчужина Чёрного моря',
     'description': 'Тёплое море, горы, древние крепости и виноградники. Крым предлагает уникальное сочетание природных красот и культурного наследия.',
     'location_name': 'Республика Крым, Россия', 'latitude': 44.9521, 'longitude': 34.1024,
     'cultural_heritage': 'Ханский дворец\nГенуэзская крепость\nСофийский собор',
     'places_to_visit': 'Ай-Петри\nЛасточкино гнездо\nМассандра\nОреанда',
     'mobility_rating': 4, 'safety_rating': 4, 'population_rating': 3, 'vegetation_rating': 4},
    {'user': users[4], 'title': 'Байкал — жемчужина Сибири',
     'description': 'Глубочайшее озеро мира с кристально чистой водой. Зимой можно увидеть невероятные ледяные пещеры, летом — насладиться горными тропами.',
     'location_name': 'Иркутская область, Россия', 'latitude': 53.5587, 'longitude': 108.1650,
     'cultural_heritage': 'Тальцы\nБурятские дацаны\nОстров Ольхон',
     'places_to_visit': 'Порт Байкал\nЛиствянка\nСлюдянка\nОзеро',
     'mobility_rating': 3, 'safety_rating': 4, 'population_rating': 1, 'vegetation_rating': 5},
    {'user': users[5], 'title': 'Алтай — горная сказка',
     'description': 'Горные реки, хвойные леса и древние курганы. Алтай — место силы, где природа в первозданном виде.',
     'location_name': 'Республика Алтай, Россия', 'latitude': 50.7117, 'longitude': 86.2050,
     'cultural_heritage': 'Курган Берельский\nКаракольские стоянки\nУч-Энактау',
     'places_to_visit': 'Марсианская долина\nТелецкое озеро\nАккем\nЧуй-Ооза',
     'mobility_rating': 2, 'safety_rating': 4, 'population_rating': 1, 'vegetation_rating': 5},
    {'user': users[6], 'title': 'Калининград — янтарный берег',
     'description': 'Древний город с прусской историей, янтарные пляжи и средневековые замки. Здесь Европа встречается с Россией.',
     'location_name': 'Калининград, Россия', 'latitude': 54.7065, 'longitude': 20.5109,
     'cultural_heritage': 'Кафедральный собор\nЗамок Мальборк\nКуршская коса',
     'places_to_visit': 'Южный парк\nРыбная деревня\nМузей Мира\nФорштадт',
     'mobility_rating': 4, 'safety_rating': 5, 'population_rating': 3, 'vegetation_rating': 4},
    {'user': users[7], 'title': 'Сочи — субтропический рай',
     'description': 'Горы, море и субтропические парки. Сочи — курортная столица России с уникальным микроклиматом.',
     'location_name': 'Сочи, Краснодарский край', 'latitude': 43.6028, 'longitude': 39.7342,
     'cultural_heritage': 'Храм Михаила Архангела\nСочинский дендропарк\nФорт Головинский',
     'places_to_visit': 'Адлер\nКрасная Поляна\nХоста\nОлимпийский парк',
     'mobility_rating': 4, 'safety_rating': 5, 'population_rating': 4, 'vegetation_rating': 5},
    {'user': users[8], 'title': 'Казань — третья столица',
     'description': 'Уникальное сочетание татарской и русской культур. Кремль, мечети и современная архитектура в одном месте.',
     'location_name': 'Казань, Татарстан', 'latitude': 55.7879, 'longitude': 49.1233,
     'cultural_heritage': 'Казанский Кремль\nМечеть Кул-Шариф\nБашня Сююмбике',
     'places_to_visit': 'Улица Баумана\nСултановский парк\nОзеро Кабан',
     'mobility_rating': 5, 'safety_rating': 5, 'population_rating': 4, 'vegetation_rating': 3},
    {'user': users[9], 'title': 'Владимир и Суздаль — Золотое кольцо',
     'description': 'Древнерусские города с белокаменными соборами и кремлями. Здесь ощущается дух русской истории.',
     'location_name': 'Владимирская область, Россия', 'latitude': 56.1322, 'longitude': 40.4066,
     'cultural_heritage': 'Успенский собор\nЗолотые ворота\nСуздальский кремль',
     'places_to_visit': 'Музей деревянного зодчества\nПокровский монастырь\nРизоположенский монастырь',
     'mobility_rating': 4, 'safety_rating': 5, 'population_rating': 2, 'vegetation_rating': 3},
    {'user': users[10], 'title': 'Мурманск — столица Арктики',
     'description': 'Полярная ночь, северное сияние и ледоколы. Мурманск — город контрастов и полярных чудес.',
     'location_name': 'Мурманская область, Россия', 'latitude': 68.9585, 'longitude': 33.0827,
     'cultural_heritage': 'Атомный ледокол «Ленин»\nПамятник военным морякам\nЦерковь Спаса на воде',
     'places_to_visit': 'Семеновское озеро\nГородская горка\nПарк Победы\nЛапландия',
     'mobility_rating': 3, 'safety_rating': 4, 'population_rating': 2, 'vegetation_rating': 2},
    {'user': users[11], 'title': 'Якутск — полюс холода',
     'description': 'Самый холодный город мира, где температура может достигать -60°C. Уникальная природа и культура якутов.',
     'location_name': 'Республика Саха, Россия', 'latitude': 62.0355, 'longitude': 129.6755,
     'cultural_heritage': 'Оленекские петроглифы\nМузей мамонта\nНаскальные рисунки',
     'places_to_visit': 'Ленские столбы\nПриленское плато\nОймякон',
     'mobility_rating': 2, 'safety_rating': 3, 'population_rating': 1, 'vegetation_rating': 3},
    {'user': users[12], 'title': 'Великий Новгород — колыбель России',
     'description': 'Древнейший город с мощными стенами кремля. Софийский собор и Новгородская республика в истории.',
     'location_name': 'Великий Новгород, Россия', 'latitude': 58.5217, 'longitude': 31.2755,
     'cultural_heritage': 'Новгородский кремль\nСофийский собор\nЯрославово дворище',
     'places_to_visit': 'Валдай\nОзеро Ильмень\nАнтониев монастырь',
     'mobility_rating': 4, 'safety_rating': 5, 'population_rating': 2, 'vegetation_rating': 4},
    {'user': users[13], 'title': 'Петергоф — русский Версаль',
     'description': 'Великолепные фонтаны, парки и дворцы. Петергоф — шедевр ландшафтной архитектуры XVIII века.',
     'location_name': 'Петергоф, Санкт-Петербург', 'latitude': 59.8800, 'longitude': 29.9070,
     'cultural_heritage': 'Верхний сад\nНижний парк\nДворец\nСамсоновский фонтан',
     'places_to_visit': 'Монплезир\nКоттедж\nКолоннада\nПричал',
     'mobility_rating': 5, 'safety_rating': 5, 'population_rating': 3, 'vegetation_rating': 5},
    {'user': users[14], 'title': 'Иркутск — ворота Байкала',
     'description': 'Деревянное зодчество, богатая история и культурная столица Восточной Сибири.',
     'location_name': 'Иркутск, Россия', 'latitude': 52.2855, 'longitude': 104.2890,
     'cultural_heritage': 'Иркутский кремль\nЗнаменский монастырь\nСпасская церковь',
     'places_to_visit': 'Набережная Ангары\nПарк Кирова\nПлощадь Революции',
     'mobility_rating': 4, 'safety_rating': 5, 'population_rating': 3, 'vegetation_rating': 3},
]

travels = []
for td in travels_data:
    if not Travel.objects.filter(title=td['title']).exists():
        t = Travel.objects.create(**td)
        print(f"   + {t.title}")
    else:
        t = Travel.objects.get(title=td['title'])
        print(f"   = {t.title}")
    travels.append(t)

# ─── 3. Фотографии путешествий ────────────────────────────────────
print("\n3. Добавление фотографий...")

PHOTOS_DIR = os.path.join(os.path.dirname(__file__), 'test_travel_photos')

photo_captions = [
    ('img1.jpg', 'Горное озеро'),
    ('img2.jpg', 'Туманный лес'),
    ('img3.jpg', 'Лодка на озере'),
    ('img4.jpg', 'Мост над морем'),
    ('img5.jpg', 'Осенний город'),
    ('img6.jpg', 'Дорожная разметка'),
    ('img7.jpg', 'Берег океана'),
    ('img8.jpg', 'Река в горах'),
    ('img9.jpg', 'Ручей в лесу'),
    ('img10.jpg', 'Эйфелева башня'),
]

uploaded = 0
for i, travel in enumerate(travels):
    fn, caption = photo_captions[i % len(photo_captions)]
    filepath = os.path.join(PHOTOS_DIR, fn)
    if os.path.exists(filepath) and not TravelImage.objects.filter(travel=travel, caption=caption).exists():
        with open(filepath, 'rb') as f:
            from django.core.files.uploadedfile import SimpleUploadedFile
            image_file = SimpleUploadedFile(fn, f.read(), content_type='image/jpeg')
            TravelImage.objects.create(travel=travel, image=image_file, caption=caption)
            uploaded += 1
            print(f"   + {fn} -> {travel.title[:30]}")
    else:
        print(f"   = {fn} (пропущено)")

print(f"   Загружено: {uploaded} фото")

# ─── 4. Комментарии ──────────────────────────────────────────────
print("\n4. Создание комментариев...")

comments_data = [
    (travels[0], users[1], 'Потрясающий город! Каждый раз нахожу что-то новое.'),
    (travels[0], users[3], 'Обязательно посетите Парк Горького на закате!'),
    (travels[1], users[0], 'Белые ночи — это что-то невероятное. Рекомендую!'),
    (travels[1], users[4], 'Эрмитаж можно обходить целую неделю и не увидеть всего.'),
    (travels[2], users[5], 'Камчатка — это另个 мир. Дикая красота!'),
    (travels[3], users[7], 'Крым — лучшее место для летнего отдыха.'),
    (travels[4], users[2], 'Байкал зимой — это сказка. Лед прозрачный как стекло.'),
    (travels[5], users[8], 'Алтай заряжает энергией на весь год!'),
    (travels[6], users[9], 'Куршская коса —must see для любителей природы.'),
    (travels[7], users[10], 'Красная Поляна зимой — идеальное место для горнолыжного.'),
    (travels[8], users[11], 'Улица Баумана — сердце Казани. Отличная еда!'),
    (travels[9], users[12], 'Суздаль — это открытый музей под открытым небом.'),
    (travels[10], users[13], 'Северное сияние в Мурманске — незабываемо!'),
    (travels[11], users[14], 'В Якутии зимой холодно, но красота того стоит.'),
    (travels[12], users[0], 'Новгородский кремль впечатляет своей мощью.'),
    (travels[13], users[1], 'Петергоф лучше посещать летом, когда работают фонтаны.'),
    (travels[14], users[3], 'Иркутск — отличная точка для поездки на Байкал.'),
    (travels[0], users[6], 'Москва ночью — совершенно другой город!'),
    (travels[4], users[9], 'Ольхон — самое мистическое место на Байкале.'),
    (travels[2], users[10], 'Обязательно попробуйте камчатские крабы!'),
]

comment_count = 0
for travel, user, text in comments_data:
    if not Comment.objects.filter(travel=travel, user=user, text=text).exists():
        Comment.objects.create(travel=travel, user=user, text=text)
        comment_count += 1

print(f"   Создано: {comment_count} комментариев")

# ─── 5. Лайки ─────────────────────────────────────────────────────
print("\n5. Создание лайков...")

like_count = 0
for travel in travels:
    likers = random.sample(users, min(random.randint(3, 10), len(users)))
    for user in likers:
        if user != travel.user:
            _, created = Like.objects.get_or_create(travel=travel, user=user)
            if created:
                like_count += 1

print(f"   Создано: {like_count} лайков")

# ─── 6. Сообщения ─────────────────────────────────────────────────
print("\n6. Создание сообщений...")

messages_data = [
    (users[1], users[0], 'Привет! Как дела с组织ом поездки на Байкал?'),
    (users[0], users[1], 'Привет! Всё отлично, уже бронирую жильё.'),
    (users[1], users[0], 'Супер! Я тоже хочу поехать. Можешь поделиться контактами?'),
    (users[3], users[5], 'Анна, привет! Видела твой пост про Алтай. Расскажи подробнее!'),
    (users[5], users[3], 'Привет, Елена! Да, конечно. Напишу тебе подробный маршрут.'),
    (users[7], users[2], 'Дима, как прошла поход на Камчатку?'),
    (users[2], users[7], 'Невероятно! Готовлю рассказ и фото. Будет интересно.'),
    (users[9], users[0], 'Алексей, планируешь поездку в Суздаль?'),
    (users[0], users[9], 'Да, думаю о мае. Поедем вместе?'),
    (users[10], users[4], 'Сергей, был в Мурманске? Как там сейчас?'),
    (users[4], users[10], 'Был в феврале. Северное сияние было шикарное!'),
]

msg_count = 0
for sender, recipient, text in messages_data:
    if not Message.objects.filter(sender=sender, recipient=recipient, text=text).exists():
        Message.objects.create(sender=sender, recipient=recipient, text=text)
        msg_count += 1

print(f"   Создано: {msg_count} сообщений")

# ─── Итого ────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("Создание тестовых данных завершено!")
print("=" * 60)

print(f"\nИтого:")
print(f"  Пользователей: {User.objects.count()}")
print(f"  Профилей: {Profile.objects.count()}")
print(f"  Путешествий: {Travel.objects.count()}")
print(f"  Фотографий: {TravelImage.objects.count()}")
print(f"  Комментариев: {Comment.objects.count()}")
print(f"  Лайков: {Like.objects.count()}")
print(f"  Сообщений: {Message.objects.count()}")

print(f"\nДанные для входа:")
print(f"  Администратор: admin / admin")
print(f"  Системный: travel / travel")
print(f"  Все тестовые: пароль travel")
