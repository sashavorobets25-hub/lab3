from django.shortcuts import render

def home(request):
    context = {
        'title': 'Головна сторінка',
        'content': 'Це головна сторінка. Звідси можна перейти на інші.',
        'is_home': True  # Вказуємо шаблону, що ми на головній
    }
    return render(request, 'lab3/page.html', context)

def page1(request):
    context = {
        'title': 'Перша сторінка',
        'content': 'Тут знаходиться контент для першої сторінки.',
        'is_home': False
    }
    return render(request, 'lab3/page.html', context)

def page2(request):
    context = {
        'title': 'Друга сторінка',
        'content': 'А це вже контент для другої сторінки.',
        'is_home': False
    }
    return render(request, 'lab3/page.html', context)
# Create your views here.
