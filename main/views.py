from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import login
from .models import Wishlist, Contact

import re
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

# ------------------------
# STATIC PAGES
# ------------------------
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def blog(request):
    return render(request, 'blog.html')

# ------------------------
# CONTACT FORM
# ------------------------
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if not re.match(r'^[A-Za-z\s]{3,}$', name):
            messages.error(request, "Name must contain only letters (min 3 chars).")
            return redirect("contact")
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Invalid email address.")
            return redirect("contact")
        if not re.match(r'^[0-9]{10}$', phone):
            messages.error(request, "Phone must be exactly 10 digits.")
            return redirect("contact")
        if len(subject) < 5:
            messages.error(request, "Subject must be at least 5 characters long.")
            return redirect("contact")
        if len(message) < 10:
            messages.error(request, "Message must be at least 10 characters long.")
            return redirect("contact")

        Contact.objects.create(
            name=name, email=email, phone=phone, subject=subject, message=message
        )
        messages.success(request, "Your message has been sent successfully!")
        return redirect("contact")
    return render(request, "contact.html")

# ------------------------
# MASTER CATEGORIES
# ------------------------
CATEGORIES = [
    {"name": "Cakes", "slug": "cakes", "image": "/static/images/cake.png"},
    {"name": "Pastries", "slug": "pastries", "image": "/static/images/pastries.png"},
    {"name": "Sweets", "slug": "sweets", "image": "/static/images/sweet.png"},
    {"name": "Gift Box", "slug": "gift-box", "image": "/static/images/faq.png"},
    {"name": "Savouries", "slug": "savouries", "image": "/static/images/mixture.png"},
    {"name": "Breads", "slug": "breads", "image": "/static/images/muffins.png"},
    {"name": "Cookies & Biscuits", "slug": "cookies-biscuits", "image": "/static/images/cococookies.png"},
    {"name": "Cream Roll", "slug": "cream-roll", "image": "/static/images/khakhar.png"},
    {"name": "Muffins & Fruit Cake", "slug": "muffins-fruit-cake", "image": "/static/images/muffins.png"},
    {"name": "Chips", "slug": "chips", "image": "/static/images/Murukku.png"},
    {"name": "Chocolates", "slug": "chocolates", "image": "/static/images/pastries.png"},
    {"name": "Rusk", "slug": "rusk", "image": "/static/images/Namak.png"},
]


# Map slug -> image for convenience
category_images = {c['slug']: c['image'] for c in CATEGORIES}

# ------------------------
# HARDCODED PRODUCTS
# ------------------------
category_products = {
    "cakes": [
        {"name": "Chocolate Cake", "price": 450},
        {"name": "Vanilla Cake", "price": 400},
        {"name": "Strawberry Cake", "price": 480},
        {"name": "Black Forest Cake", "price": 500},
        {"name": "Pineapple Cake", "price": 420},
        {"name": "Red Velvet Cake", "price": 460},
        {"name": "Coffee Cake", "price": 430},
        {"name": "Butterscotch Cake", "price": 450},
        {"name": "Lemon Cake", "price": 440},
    ],
    "pastries": [
        {"name": "Black Forest Pastry", "price": 120},
        {"name": "Red Velvet Pastry", "price": 150},
        {"name": "Vanilla Pastry", "price": 130},
        {"name": "Chocolate Pastry", "price": 140},
        {"name": "Strawberry Pastry", "price": 135},
        {"name": "Coffee Pastry", "price": 125},
        {"name": "Pineapple Pastry", "price": 145},
        {"name": "Almond Pastry", "price": 150},
        {"name": "Caramel Pastry", "price": 140},
    ],
    "sweets": [
        {"name": "Rasgulla", "price": 250},
        {"name": "Gulab Jamun", "price": 220},
        {"name": "Kaju Katli", "price": 300},
        {"name": "Motichoor Ladoo", "price": 280},
        {"name": "Soan Papdi", "price": 200},
        {"name": "Peda", "price": 240},
        {"name": "Milk Barfi", "price": 260},
        {"name": "Coconut Ladoo", "price": 230},
        {"name": "Chocolate Ladoo", "price": 270},
    ],
    "gift-box": [
        {"name": "Assorted Sweets Box", "price": 600},
        {"name": "Dry Fruit Box", "price": 800},
        {"name": "Premium Chocolate Box", "price": 900},
        {"name": "Celebration Box", "price": 850},
        {"name": "Festive Box", "price": 750},
        {"name": "Luxury Box", "price": 950},
        {"name": "Bakery Box", "price": 700},
        {"name": "Mini Treat Box", "price": 650},
        {"name": "Special Gift Box", "price": 800},
    ],
    "savouries": [
        {"name": "Mixture", "price": 120},
        {"name": "Murukku", "price": 90},
        {"name": "Chivda", "price": 110},
        {"name": "Sev", "price": 100},
        {"name": "Masala Peanuts", "price": 95},
        {"name": "Cheese Balls", "price": 130},
        {"name": "Mathri", "price": 115},
        {"name": "Fried Dal", "price": 105},
        {"name": "Spicy Corn", "price": 120},
    ],
    "breads": [
        {"name": "Fresh Bread Loaf", "price": 60},
        {"name": "Whole Wheat Bread", "price": 70},
        {"name": "Multigrain Bread", "price": 80},
        {"name": "Garlic Bread", "price": 85},
        {"name": "Butter Bread", "price": 75},
        {"name": "Brown Bread", "price": 65},
        {"name": "Seeded Bread", "price": 90},
        {"name": "French Bread", "price": 95},
        {"name": "Sourdough Bread", "price": 100},
    ],
    "cookies-biscuits": [
        {"name": "Butter Cookies", "price": 150},
        {"name": "Chocolate Chip Cookies", "price": 180},
        {"name": "Oatmeal Cookies", "price": 160},
        {"name": "Almond Cookies", "price": 170},
        {"name": "Cashew Cookies", "price": 175},
        {"name": "Sugar Cookies", "price": 155},
        {"name": "Ginger Cookies", "price": 165},
        {"name": "Peanut Cookies", "price": 180},
        {"name": "Vanilla Cookies", "price": 160},
    ],
    "cream-roll": [
        {"name": "Vanilla Cream Roll", "price": 90},
        {"name": "Chocolate Cream Roll", "price": 100},
        {"name": "Strawberry Cream Roll", "price": 110},
        {"name": "Coffee Cream Roll", "price": 95},
        {"name": "Pineapple Cream Roll", "price": 105},
        {"name": "Black Forest Roll", "price": 115},
        {"name": "Butterscotch Roll", "price": 100},
        {"name": "Mango Cream Roll", "price": 110},
        {"name": "Blueberry Roll", "price": 120},
    ],
    "muffins-fruit-cake": [
        {"name": "Blueberry Muffin", "price": 60},
        {"name": "Fruit Cake Slice", "price": 80},
        {"name": "Chocolate Muffin", "price": 70},
        {"name": "Banana Muffin", "price": 65},
        {"name": "Strawberry Muffin", "price": 75},
        {"name": "Coffee Muffin", "price": 70},
        {"name": "Pineapple Muffin", "price": 80},
        {"name": "Mixed Fruit Cake", "price": 85},
        {"name": "Walnut Fruit Cake", "price": 90},
    ],
    "chips": [
        {"name": "Potato Chips", "price": 50},
        {"name": "Banana Chips", "price": 60},
        {"name": "Masala Chips", "price": 55},
        {"name": "Corn Chips", "price": 65},
        {"name": "Cheese Chips", "price": 70},
        {"name": "Spicy Potato Chips", "price": 60},
        {"name": "Plain Banana Chips", "price": 55},
        {"name": "Sweet Potato Chips", "price": 65},
        {"name": "Vegetable Chips", "price": 60},
    ],
    "chocolates": [
        {"name": "Milk Chocolate", "price": 120},
        {"name": "Dark Chocolate", "price": 150},
        {"name": "White Chocolate", "price": 140},
        {"name": "Almond Chocolate", "price": 160},
        {"name": "Hazelnut Chocolate", "price": 170},
        {"name": "Caramel Chocolate", "price": 150},
        {"name": "Fruit & Nut Chocolate", "price": 165},
        {"name": "Coffee Chocolate", "price": 155},
        {"name": "Mint Chocolate", "price": 145},
    ],
    "rusk": [
        {"name": "Crispy Rusk", "price": 90},
        {"name": "Elaichi Rusk", "price": 100},
        {"name": "Butter Rusk", "price": 95},
        {"name": "Chocolate Rusk", "price": 105},
        {"name": "Almond Rusk", "price": 110},
        {"name": "Pista Rusk", "price": 115},
        {"name": "Coconut Rusk", "price": 100},
        {"name": "Honey Rusk", "price": 105},
        {"name": "Vanilla Rusk", "price": 95},
    ],
}

# ------------------------
# SHOW ALL CATEGORIES
# ------------------------
def product_list(request):
    """Show all categories with images"""
    # Pass as a list of dictionaries with name, slug, and image
    categories = [
        {"name": cat["name"], "slug": cat["slug"], "image": cat["image"]}
        for cat in CATEGORIES
    ]
    return render(request, "product_list.html", {"categories": categories})
# ------------------------
# HELPER FUNCTION
# ------------------------
def get_product_by_slug(slug):
    """Search product by slugified name"""
    slug = slug.lower().replace(" ", "-")
    for cat_products in category_products.values():
        for p in cat_products:
            product_slug = p['name'].lower().replace(" ", "-")
            if product_slug == slug:
                return p
    return None



# ------------------------
# DISPLAY CATEGORY PRODUCTS
# ------------------------
def category_view(request, category_name):
    category = next((c for c in CATEGORIES if c["slug"] == category_name), None)
    if not category:
        raise Http404("Category not found")

    products = category_products.get(category_name, [])
    for i, p in enumerate(products):
        if "id" not in p:
            p["id"] = i + 1
        if "image" not in p:
            p["image"] = category["image"]
        if "in_wishlist" not in p:
            p["in_wishlist"] = False
        if "slug" not in p:
            p["slug"] = p["name"].lower().replace(" ", "-")  # generate slug

    return render(request, "category.html", {
        "category": category,
        "products": products,
    })

# ------------------------
# PRODUCT DETAIL
# ------------------------
def product_detail(request, product_slug):
    product = get_product_by_slug(product_slug)
    if not product:
        raise Http404("Product not found")
    return render(request, "product_detail.html", {"product": product})

# ------------------------
# DELIVERY DETAIL
# ------------------------
def delivery_detail(request, product_slug):
    product = get_product_by_slug(product_slug)
    if not product:
        raise Http404("Product not found")
    if request.method == "POST":
        return redirect("payment", product_slug=product_slug)
    return render(request, "delivery_detail.html", {"product": product})

# ------------------------
# PAYMENT VIEW
# ------------------------
@login_required
def payment_view(request, product_slug):
    product = get_product_by_slug(product_slug)
    if not product:
        raise Http404("Product not found")
    return render(request, "payment.html", {"product": product})



# ------------------------
# USER REGISTRATION
# ------------------------
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect("register")

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        messages.success(request, "Registration successful!")
        return redirect("home")

    return render(request, "register.html")
# ------------------------
# WISHLIST
# ------------------------
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# This is your hardcoded category_products dictionary
from .views import category_products  # Make sure it's imported

# We'll store wishlist in session for simplicity
@login_required
def wishlist_view(request):
    # Get wishlist from session or initialize empty list
    wishlist = request.session.get("wishlist", [])
    
    # Build list of product dicts
    wishlist_items = []
    for slug in wishlist:
        product = get_product_by_slug(slug)
        if product:
            wishlist_items.append({"product": product})
    
    return render(request, "wishlist.html", {"wishlist_items": wishlist_items})


@login_required
def add_to_wishlist(request, product_slug):
    wishlist = request.session.get("wishlist", [])
    if product_slug not in wishlist:
        wishlist.append(product_slug)
        request.session["wishlist"] = wishlist
        messages.success(request, "Added to wishlist!")
    return redirect("wishlist")


@login_required
def remove_from_wishlist(request, product_slug):
    wishlist = request.session.get("wishlist", [])
    if product_slug in wishlist:
        wishlist.remove(product_slug)
        request.session["wishlist"] = wishlist
        messages.success(request, "Removed from wishlist!")
    return redirect("wishlist")


# Utility function to find product by slug
def get_product_by_slug(slug):
    slug = slug.lower()
    for plist in category_products.values():
        for p in plist:
            product_slug = p['name'].lower().replace(" ", "-")
            if product_slug == slug:
                # Add 'id' and 'image' if not present
                if 'id' not in p:
                    p['id'] = product_slug  # use slug as ID for session tracking
                if 'image' not in p:
                    p['image'] = "/static/images/default.png"  # fallback image
                return p
    return None
