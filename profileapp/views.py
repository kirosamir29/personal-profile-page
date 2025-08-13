from django.shortcuts import render

def profile(request):
    context = {
        'name': 'KIROV',
        'bio': 'ANDROID || FLUTTER DEVELOPER',
        'skills': ['Kotlin', 'Dart', 'Python', 'Flutter', 'Android','Django'],
    }
    return render(request, 'profile.html', context)
