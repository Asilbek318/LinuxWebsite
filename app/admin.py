from django.contrib import admin
from .models import (
    SiteSettings, Banner, Statistic, Testimonial,
    Category, Course, Lesson, Branch, Registration
)



# ============== SAYT SOZLAMALARI ==============



@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'phone', 'email']




# ============== BOSH SAHIFA ==============



@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ['title', 'value', 'order']
    list_editable = ['order']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'is_active']
    list_filter = ['is_active']




# ============== KURSLAR ==============



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'course_type', 'level', 'price', 'is_active']
    list_filter = ['category', 'course_type', 'level', 'is_active']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order', 'is_active']
    list_filter = ['course', 'is_active']
    list_editable = ['order', 'is_active']




# ============== FILIALLAR ==============



@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'is_active']
    list_filter = ['is_active']
    prepopulated_fields = {'slug': ('name',)}




# ============== RO'YXATDAN O'TISH ==============



@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'phone', 'course', 'branch', 'status', 'created_at']
    list_filter = ['status', 'course', 'branch', 'created_at']
    search_fields = ['full_name', 'phone', 'telegram_username']
    list_editable = ['status']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
