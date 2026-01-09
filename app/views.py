from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import (
    SiteSettings, Banner, Statistic, Testimonial,
    Category, Course, Lesson, Branch, Registration
)



# ============== BOSH SAHIFA ==============



def home(request):
    banners = Banner.objects.filter(is_active=True)
    statistics = Statistic.objects.all()
    testimonials = Testimonial.objects.filter(is_active=True)
    courses = Course.objects.filter(is_active=True)[:6]
    categories = Category.objects.filter(is_active=True)

    context = {
        'banners': banners,
        'statistics': statistics,
        'testimonials': testimonials,
        'courses': courses,
        'categories': categories,
    }
    return render(request, 'home.html', context)



# ============== KURSLAR ==============



def course_list(request):
    courses = Course.objects.filter(is_active=True)
    categories = Category.objects.filter(is_active=True)

    # Kategoriya bo'yicha filtr
    category_slug = request.GET.get('category')
    if category_slug:
        courses = courses.filter(category__slug=category_slug)

    # Turi bo'yicha filtr (online/offline)
    course_type = request.GET.get('type')
    if course_type:
        courses = courses.filter(course_type=course_type)

    # Daraja bo'yicha filtr
    level = request.GET.get('level')
    if level:
        courses = courses.filter(level=level)

    context = {
        'courses': courses,
        'categories': categories,
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, is_active=True)
    lessons = course.lessons.filter(is_active=True)
    related_courses = Course.objects.filter(
        category=course.category,
        is_active=True
    ).exclude(id=course.id)[:3]

    context = {
        'course': course,
        'lessons': lessons,
        'related_courses': related_courses,
    }
    return render(request, 'courses/course_detail.html', context)




# ============== FILIALLAR ==============



def branch_list(request):
    branches = Branch.objects.filter(is_active=True)

    context = {
        'branches': branches,
    }
    return render(request, 'branches/branch_list.html', context)


def branch_detail(request, slug):
    branch = get_object_or_404(Branch, slug=slug, is_active=True)
    courses = Course.objects.filter(is_active=True)

    context = {
        'branch': branch,
        'courses': courses,
    }
    return render(request, 'branches/branch_detail.html', context)




# ============== RO'YXATDAN O'TISH ==============



def registration(request):
    courses = Course.objects.filter(is_active=True)
    branches = Branch.objects.filter(is_active=True)

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        telegram_username = request.POST.get('telegram_username', '')
        course_id = request.POST.get('course')
        branch_id = request.POST.get('branch')

        # Kursni olish
        course = None
        if course_id:
            course = Course.objects.get(id=course_id)

        # Filialni olish
        branch = None
        if branch_id:
            branch = Branch.objects.get(id=branch_id)

        # Saqlash (Telegram xabar avtomatik yuboriladi)
        Registration.objects.create(
            full_name=full_name,
            phone=phone,
            telegram_username=telegram_username,
            course=course,
            branch=branch,
        )

        messages.success(request, "Ro'yxatdan muvaffaqiyatli o'tdingiz!")
        return redirect('registration_success')

    context = {
        'courses': courses,
        'branches': branches,
    }
    return render(request, 'registration/registration.html', context)


def registration_success(request):
    return render(request, 'registration/success.html')




# ============== BIZ HAQIMIZDA ==============



def about(request):
    settings = SiteSettings.objects.first()
    statistics = Statistic.objects.all()
    testimonials = Testimonial.objects.filter(is_active=True)

    context = {
        'settings': settings,
        'statistics': statistics,
        'testimonials': testimonials,
    }
    return render(request, 'about.html', context)



# ============== ALOQA ==============



def contact(request):
    settings = SiteSettings.objects.first()
    branches = Branch.objects.filter(is_active=True)

    context = {
        'settings': settings,
        'branches': branches,
    }
    return render(request, 'contact.html', context)