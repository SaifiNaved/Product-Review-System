
from django.urls import path
from . import views

urlpatterns = [
    
    path('products/<int:pk>/' , views.Crud_product.as_view()),
    path('products/' , views.AllProducts.as_view()),
    path('products/reviews/<int:pk>/' , views.Reviews.as_view()),
    path('products/reviews/' , views.Create_List_Reviews.as_view()),
    
]