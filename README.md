# Ex.05 Restaurant Website
# Date: 07-12-2026
# AIM:
To develop a Django restaurant website to display the restaurant menu, administration team, opening hours, and contact details.

# DESIGN STEPS:
## Step 1:
Requirement collection.

## Step 2:
Creating the layout using HTML and CSS.

## Step 3:
Updating the sample content.

## Step 4:
Choose the appropriate style and color scheme.

## Step 5:
Validate the layout in various browsers.

## Step 6:
Validate the HTML code.

## Step 7:
Publish the website in the given URL.

# PROGRAM:

## `softapp/views.py`

```python
from django.shortcuts import render


def home(request):
    return render(request, 'index.html')


def menu(request):
    dishes = [
        (1, 'Chargrilled Herb Chicken', '340', 'Flame-seared chicken with garlic herb glaze and roasted potatoes.', 'dish1.jpg'),
        (2, 'Smoked Pepper Steak', '480', 'Tender seared steak finished with crushed black pepper jus.', 'dish2.jpg'),
        (3, 'Spiced Goat Roast', '420', 'Slow-roasted goat tossed in cracked spices and caramelized onions.', 'dish3.jpg'),
        (4, 'Crispy Peri-Peri Tenders', '260', 'Golden crispy strips with tangy citrus-chili dip.', 'dish4.jpg'),
        (5, 'Avocado Grain Bowl', '290', 'Fresh avocado, toasted grains, cherry tomatoes, and lime dressing.', 'dish5.jpg'),
        (6, 'Roasted Tomato Penne', '270', 'Penne folded in slow-simmered tomato basil sauce and herbs.', 'dish6.jpg'),
        (7, 'Hearth Flatbread', '310', 'Crisp stone-baked flatbread topped with melted cheese and olives.', 'dish7.jpg'),
        (8, 'Smoky BBQ Skewers', '320', 'Char-kissed skewers with bell peppers and sweet-smoky glaze.', 'dish8.jpg'),
        (9, 'Garden Harvest Salad', '220', 'Crisp greens, cucumbers, sweet corn, and honey vinaigrette.', 'dish9.jpg'),
        (10, 'Chilled Mango Cooler', '150', 'Refreshing ripe mango blend served frosty over ice.', 'dish10.jpg'),
        (11, 'Iced Americano Mocha', '160', 'Bold espresso shot layered with rich dark cocoa.', 'dish11.jpg'),
        (12, 'Warm Chocolate Lava Cake', '190', 'Soft chocolate cake with a warm molten center.', 'dish12.jpg'),
    ]
    return render(request, 'menu.html', {'dishes': dishes})


def administration(request):
    staff = [
        ('Tariq Rahman', 'Founder & Managing Director', 'staff1.jpg'),
        ('Nadia Krishnan', 'Executive Head Chef', 'staff2.jpg'),
        ('Rohan Deshmukh', 'General Operations Manager', 'staff3.jpg'),
        ('Meera Nair', 'Sous Chef & Menu R&D Lead', 'staff4.jpg'),
        ('Daniel Joseph', 'Hospitality & Guest Relations Head', 'staff5.jpg'),
        ('Farah Siddiqui', 'Supply Chain & Quality Manager', 'staff6.jpg'),
    ]
    return render(request, 'administration.html', {'staff': staff})


def contact(request):
    return render(request, 'contact.html')
```

## `softapp/urls.py`

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('administration/', views.administration, name='administration'),
    path('contact/', views.contact, name='contact'),
]
```

## `fatheen/urls.py`

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('softapp.urls')),
]
```

## `softapp/templates/index.html`

```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ember &amp; Hearth | Home</title>
    <link rel="stylesheet" href="{% static 'style.css' %}">
</head>
<body>
    <div class="container">
        <header class="brand-header">
            <img src="{% static 'logo.png' %}" alt="Ember and Hearth Logo" class="brand-logo">
            <div class="brand-name">EMBER &amp; HEARTH</div>
        </header>

        <nav class="navbar">
            <a href="{% url 'home' %}" class="active">Home</a>
            <a href="{% url 'menu' %}">Menu</a>
            <a href="{% url 'administration' %}">Administration</a>
            <a href="{% url 'contact' %}">Contact Us</a>
        </nav>

        <section class="hero-banner">
            <img src="{% static 'banner.jpg' %}" alt="Weekend Special Banner" class="hero-bg">
            <div class="hero-content">
                <h1>30% Off This Weekend</h1>
                <p>Enjoy wood-fired mains, house-crafted bowls, and seasonal specials all weekend long.</p>
            </div>
        </section>

        <section class="three-col">
            <article class="info-card">
                <h2>Our New Menu</h2>
                <img src="{% static 'menu-card.jpg' %}" alt="Our New Menu">
                <p>Explore our freshly updated seasonal lineup of grills, plates, salads, and desserts.</p>
                <a href="{% url 'menu' %}" class="card-link">See our new menu</a>
            </article>

            <article class="info-card">
                <h2>Book a table</h2>
                <img src="{% static 'table-card.jpg' %}" alt="Book a table">
                <p>Reserve your table for lunch, dinner, family gatherings, or special occasions.</p>
                <a href="{% url 'contact' %}" class="card-link">Book your table now</a>
            </article>

            <article class="info-card">
                <h2>Opening Hours</h2>
                <img src="{% static 'hours-card.jpg' %}" alt="Opening Hours">
                <ul class="hours-list">
                    <li>Mon - Fri: 11am - 10pm</li>
                    <li>Sat: 11am - 11pm</li>
                    <li>Sun: 12pm - 9:30pm</li>
                </ul>
            </article>
        </section>

        <footer class="site-footer">
            <img src="{% static 'logo.png' %}" alt="Ember and Hearth" class="footer-logo">
            <div class="footer-credit">Designed and Developed by Mohamed Fatheen</div>
        </footer>
    </div>
</body>
</html>
```

## `softapp/templates/menu.html`

```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ember &amp; Hearth | Menu</title>
    <link rel="stylesheet" href="{% static 'style.css' %}">
</head>
<body>
    <div class="container">
        <header class="brand-header">
            <img src="{% static 'logo.png' %}" alt="Ember and Hearth Logo" class="brand-logo">
            <div class="brand-name">EMBER &amp; HEARTH</div>
        </header>

        <nav class="navbar">
            <a href="{% url 'home' %}">Home</a>
            <a href="{% url 'menu' %}" class="active">Menu</a>
            <a href="{% url 'administration' %}">Administration</a>
            <a href="{% url 'contact' %}">Contact Us</a>
        </nav>

        <div class="page-heading">
            <h1>Our Menu</h1>
            <p>12 signature dishes made fresh to order</p>
        </div>

        <section class="menu-grid">
            {% for number, name, price, description, image in dishes %}
            <div class="dish-card">
                <img src="{% static image %}" alt="{{ name }}">
                <div class="dish-top">
                    <span class="dish-name">{{ number }}. {{ name }}</span>
                    <span class="dish-price">₹{{ price }}</span>
                </div>
                <p class="dish-desc">{{ description }}</p>
            </div>
            {% endfor %}
        </section>

        <footer class="site-footer">
            <img src="{% static 'logo.png' %}" alt="Ember and Hearth" class="footer-logo">
            <div class="footer-credit">Designed and Developed by Mohamed Fatheen</div>
        </footer>
    </div>
</body>
</html>
```

# OUTPUT:
![alt text](<Screenshot 2026-12-07 134001.png>)
![alt text](<Screenshot 2026-12-07 134017.png>)
![alt text](image.png)
# RESULT:
The Django restaurant website for Ember & Hearth was developed and completed successfully.
