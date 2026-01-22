from django.shortcuts import render,redirect

from django.views import View
from users.forms import SignupForm
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse

from users.forms import LoginForm


# Create your views here.

class Register(View):
    def get(self, request):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, "register.html", context)

    def post(self, request):
        form_instance = SignupForm(request.POST, request.FILES)

        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:userlogin')

        # MUST return something when form is invalid
        return render(request, "register.html", {'form': form_instance})


from users.forms import LoginForm
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
class UserLogin(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, "userlogin.html", context)

    def post(self, request):
        form = LoginForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data
            U = data['username']
            P = data['password']

            user = authenticate(username=U, password=P)

            if user:
                login(request, user)
                return redirect('users:home')
            else:
                messages.error(request, 'invalid user credentials')
                return redirect('users:userlogin')



class UserLogout(View):
    def get(self, request):
        logout(request)
        return redirect('users:userlogin')