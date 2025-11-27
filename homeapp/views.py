from django.shortcuts import render, get_object_or_404
from .models import *
from django.db.models import Q
from django.core.paginator import Paginator,InvalidPage,EmptyPage

# Create your views here.

def home(request,c_slug=None):
    c_page=None
    if c_slug != None:
        c_page=get_object_or_404(Category,slug=c_slug)
        all_product = Product.objects.filter(category=c_page, available=True)
    else:
        all_product=Product.objects.all().filter(available=True)
    all_category = Category.objects.all()
    paginator=Paginator(all_product,4) # here, 4 products per page
    try:
        page=request.GET.get('page','1') # picking page no from url
        pro=paginator.page(page) # load correct page
    except(InvalidPage,EmptyPage):
        pro=paginator.page(Paginator.num_pages) # if invalid or empty page load the last page
    return render(request,'index.html',{
        'all_product':pro,
        'all_category':all_category,
        'current_category': c_page
    })

def detail(request,c_slug,p_slug):
    try:
        all_product=Product.objects.get(category__slug=c_slug,slug=p_slug)
    except Exception as e:
        raise e
    return render(request,'detail.html', {'all_product': all_product})

def searching(request):
    if 'q' in request.GET:
        query=request.GET.get('q')
        prod=Product.objects.all().filter(Q(name__contains=query)|Q(description__contains=query))
    return render(request,'search.html',{'prod':prod,'query':query})
