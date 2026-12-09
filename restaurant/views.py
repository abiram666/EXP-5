from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def menu(request):
    foods = [
        ("Margherita Pizza", "Fresh tomato, cheese and basil", "₹180"),
        ("Veg Burger", "Vegetable patty with fresh lettuce", "₹120"),
        ("Paneer Wrap", "Paneer, onion and mint sauce", "₹150"),
        ("Masala Dosa", "Crispy dosa with sambar", "₹90"),
        ("Veg Fried Rice", "Rice tossed with fresh vegetables", "₹140"),
        ("White Sauce Pasta", "Creamy pasta with herbs", "₹170"),
        ("French Fries", "Crispy salted potato fries", "₹80"),
        ("Paneer Tikka", "Grilled paneer with spices", "₹190"),
        ("Club Sandwich", "Three-layer vegetable sandwich", "₹130"),
        ("Mushroom Soup", "Warm and creamy mushroom soup", "₹100"),
        ("Chocolate Brownie", "Soft chocolate brownie", "₹110"),
        ("Fresh Lime Juice", "Fresh lime with a little mint", "₹60"),
    ]
    return render(request, "menu.html", {"foods": foods})

def administration(request):
    staff = [
        ("Arun Kumar", "Restaurant Manager", "AK"),
        ("Priya S", "Head Chef", "PS"),
        ("Karthik R", "Assistant Chef", "KR"),
        ("Divya M", "Customer Relations", "DM"),
        ("Rahul V", "Cashier", "RV"),
        ("Meena K", "Service Supervisor", "MK"),
    ]
    return render(request, "administration.html", {"staff": staff})

def contact(request):
    return render(request, "contact.html")
