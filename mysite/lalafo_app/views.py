from django.views.generic import ListView, DetailView
from .models import Category, Product


class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'categories'
    template_name = 'category_list.html'


class ProductListView(ListView):
    queryset = Product.objects.all()
    context_object_name = 'products'
    template_name = 'product_list.html'


class ProductDetailView(DetailView):
    queryset = Product.objects.all()
    context_object_name = 'products'
    template_name = 'product_detail.html'