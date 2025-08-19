from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blog/', views.blog, name='blog'),

    # Categories & products
    path("products/", views.product_list, name="product_list"),
    path("products/<str:category_name>/", views.category_view, name="category_view"),

    # Wishlist
    path("wishlist/", views.wishlist_view, name="wishlist"),
    path("wishlist/add/<str:product_slug>/", views.add_to_wishlist, name="add_to_wishlist"),
    path("wishlist/remove/<str:product_slug>/", views.remove_from_wishlist, name="remove_from_wishlist"),

    # Product & checkout
    path("product/<str:product_slug>/", views.product_detail, name="product_detail"),
    path("delivery/<str:product_slug>/", views.delivery_detail, name="delivery_detail"),
    path("payment/<str:product_slug>/", views.payment_view, name="payment"),

    # Auth
    path('login/', auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path('logout/', auth_views.LogoutView.as_view(next_page="/"), name="logout"),
    path('register/', views.register, name='register'),
]
