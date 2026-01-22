# from django.http import HttpResponse
from django.shortcuts import render,redirect
from books.forms import AddBookForm
from books.models import AddBook
from django.views import View
class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class Addbooks(View):
    def get(self, request):
        form_instance = AddBookForm()
        context = {'form': form_instance}
        return render(request, 'addemployee.html', context)
    def post(self, request):
        form_instance = AddBookForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')
class Viewbooks(View):
    def get(self, request):
        b = AddBook.objects.all()
        print(b)
        context = {'books':b}
        return render(request, 'viewemployee.html',context)
class  Details(View):
    def get(self, request,i):
        b=AddBook.objects.get(id=i)
        context = {'books':b}
        return render(request, 'details.html',context)
# def viewbooks(request):
#     b = AddBook.objects.all()
#     print(b)
#     context = {'company':b}
#     return render(request, 'viewemployee.html',context)
# def details(request,i):
#     if request.method == "GET":
#         b = AddBook.objects.get(id=i)
#         print(b)
#         context = {'company': b}
#         return render(request, 'details.html', context)

class DeleteBook(View):
    def get(self, request, i):
        b=AddBook.objects.get(id=i)
        b.delete()
        return redirect('books:viewbooks')
# def delete(request,i):
#     if request.method == "GET":
#         b = AddBook.objects.get(id=i)
#         b.delete()
#         return redirect('company:viewbooks')
class EditBook(View):
    def get(self, request, i):
        b=AddBook.objects.get(id=i)
        form_instance = AddBookForm(instance=b)
        context = {'form': form_instance}
        return render(request, 'edit.html', context)

    def post(self, request, i):
        b=AddBook.objects.get(id=i)
        form_instance = AddBookForm(
            request.POST,
            request.FILES,
            instance=b
        )
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')

# def edit(request,i):
#     if request.method == "GET":
#         b = AddBook.objects.get(id=i)
#         form_instance = AddBookForm(instance=b)
#         context = {'form': form_instance}
#         return render(request, 'edit.html', context)
#     if (request.method == "POST"):
#         b = AddBook.objects.get(id=i)
#         form_instance = AddBookForm(request.POST, request.FILES,instance=b)
#         if (form_instance.is_valid()):
#             form_instance.save()
#             return redirect('company:viewbooks')

from django.db.models import Q

class SearchBook(View):
    def get(self, request):
        query = request.GET.get("q")
        books = []

        if query:
            books = AddBook.objects.filter(
                Q(title__icontains=query) |
                Q(author__icontains=query) |
                Q(price__icontains=query) |
                Q(language__icontains=query)
            )

        context = {'books': books}
        return render(request, 'search.html', context)
