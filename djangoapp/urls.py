from django.urls import path
from . import views



urlpatterns = [
    path('', views.home_page),
    path('product/<int:pk>', views.product_page),
    path('category/<int:pk>', views.category_page),
    path('add_new', views.add_new_page),
    path('register', views.register_page),
    path('logout/', views.logout_user),
    path('login', views.login_page)
]