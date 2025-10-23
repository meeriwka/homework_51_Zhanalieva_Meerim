from django.shortcuts import render, redirect
from random import randint

class Cat:
    HAPPY_IMG = '/static/img/happy_cat.jpg'
    NORMAL_IMG = '/static/img/normal_cat.jpg'
    SAD_IMG = '/static/img/sad_cat.jpg'

    def __init__(self, name, age=1, fullness=40, happiness=40, sleeping=False):
        self.name = name
        self.age = age
        self.fullness = fullness
        self.happiness = happiness
        self.sleeping = sleeping

    def feed(self):
        if self.sleeping:
            return
        self.fullness += 15
        self.happiness += 5
        if self.fullness > 100:
            self.fullness = 100
            self.happiness -= 30
        if self.happiness > 100:
            self.happiness = 100

    def play(self):
        if self.sleeping:
            self.sleeping = False
            self.happiness -= 5
            return
        if randint(1, 3) == 1:
            self.happiness = 30
        else:
            self.happiness = min(100, self.happiness + 15)
            self.fullness = max(0, self.fullness - 10)

    def sleep(self):
        self.sleeping = True

    def get_image(self):
        if self.happiness >= 80:
            return self.HAPPY_IMG
        elif self.happiness >= 30:
            return self.NORMAL_IMG
        else:
            return self.SAD_IMG


cat = None

def index_view(request):
    global cat
    if request.method == 'POST':
        name = request.POST.get('name')
        cat = Cat(name)
        return redirect('cat_info')
    return render(request, 'index.html')

def cat_info_view(request):
    global cat
    if not cat:
        return redirect('index')

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'feed':
            cat.feed()
        elif action == 'play':
            cat.play()
        elif action == 'sleep':
            cat.sleep()

    return render(request, 'cat_info.html', {'cat': cat})
