from django.db import models
import requests
from django.conf import settings


# ============== SAYT SOZLAMALARI ==============

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default='Linux Ta\'lim')
    logo = models.ImageField(upload_to='settings/', blank=True, null=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    telegram = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    about_text = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Sayt sozlamalari'
        verbose_name_plural = 'Sayt sozlamalari'

    def __str__(self):
        return self.site_name


# ============== BOSH SAHIFA ==============

class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='banners/')
    button_text = models.CharField(max_length=50, blank=True)
    button_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Banner'
        verbose_name_plural = 'Bannerlar'

    def __str__(self):
        return self.title


class Statistic(models.Model):
    icon = models.CharField(max_length=50)
    title = models.CharField(max_length=100)
    value = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = 'Statistika'
        verbose_name_plural = 'Statistikalar'

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    avatar = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    role = models.CharField(max_length=100)
    content = models.TextField()
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Sharh'
        verbose_name_plural = 'Sharhlar'

    def __str__(self):
        return self.name



# ============== KURSLAR ==============



class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'

    def __str__(self):
        return self.name


class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Boshlang\'ich'),
        ('intermediate', 'O\'rta'),
        ('advanced', 'Murakkab'),
    ]

    TYPE_CHOICES = [
        ('offline', 'Offline'),
        ('online', 'Online'),
    ]

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='courses')
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='courses/')

    course_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='offline')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    duration = models.CharField(max_length=50)
    price = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'

    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    video_url = models.URLField()
    duration = models.PositiveIntegerField(default=0)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Dars'
        verbose_name_plural = 'Darslar'

    def __str__(self):
        return self.title


# ============== FILIALLAR ==============


class Branch(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    image = models.ImageField(upload_to='branches/', blank=True, null=True)
    map_embed = models.TextField(blank=True)
    working_hours = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Filial'
        verbose_name_plural = 'Filiallar'

    def __str__(self):
        return self.name



# ============== RO'YXATDAN O'TISH ==============


class Registration(models.Model):
    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('contacted', 'Bog\'lanildi'),
        ('enrolled', 'Qabul qilindi'),
        ('rejected', 'Rad etildi'),
    ]

    full_name = models.CharField(max_length=100, verbose_name='To\'liq ism')
    phone = models.CharField(max_length=20, verbose_name='Telefon')
    telegram_username = models.CharField(max_length=100, blank=True, verbose_name='Telegram')

    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, related_name='registrations')
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True, related_name='registrations')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    note = models.TextField(blank=True, verbose_name='Izoh')

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Ro\'yxatdan o\'tish'
        verbose_name_plural = 'Ro\'yxatdan o\'tganlar'

    def __str__(self):
        return f"{self.full_name} - {self.course}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new:
            self.send_telegram_notification()

    def send_telegram_notification(self):

        """Telegram botga xabar yuborish"""

        bot_token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.TELEGRAM_CHAT_ID

        message = f"""
🆕 <b>Yangi ro'yxatdan o'tish!</b>

👤 <b>Ism:</b> {self.full_name}
📞 <b>Telefon:</b> {self.phone}
📱 <b>Telegram:</b> @{self.telegram_username if self.telegram_username else 'Kiritilmagan'}

📚 <b>Kurs:</b> {self.course.title if self.course else 'Tanlanmagan'}
🏢 <b>Filial:</b> {self.branch.name if self.branch else 'Online'}

🕐 <b>Vaqt:</b> {self.created_at.strftime('%d.%m.%Y %H:%M')}
        """

        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

        try:
            requests.post(url, data={
                'chat_id': chat_id,
                'text': message,
                'parse_mode': 'HTML'
            })
        except Exception as e:
            print(f"Telegram xatolik: {e}")