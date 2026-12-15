from django.shortcuts import render

def book_detail(request):
    return render(request, 'book_detail.html')
