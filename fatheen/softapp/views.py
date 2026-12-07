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
