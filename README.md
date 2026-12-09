# Ex.05 Complex Problem: Restaurant Website
## Date:

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```
<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Green Bite Restaurant</title>
<link rel="stylesheet" href="style.css"></head><body><header class="site-header">
  <a class="logo" href="index.html">GREEN <span>BITE</span></a>
  <nav>
    <a href="index.html">Home</a>
    <a href="menu.html">Menu</a>
    <a href="administration.html">Administration</a>
    <a href="contact.html">Contact Us</a>
  </nav>
</header>
<section class="page-title"><h1>Our Administration</h1><p>Meet the people behind Green Bite</p></section>
<main class="staff-grid">
<article class="staff-card"><img src="https://i.pravatar.cc/180?img=12" alt="Arun Kumar"><h3>Arun Kumar</h3><p>Restaurant Manager</p></article>
<article class="staff-card"><img src="https://i.pravatar.cc/180?img=47" alt="Priya S"><h3>Priya S</h3><p>Head Chef</p></article>
<article class="staff-card"><img src="https://i.pravatar.cc/180?img=13" alt="Karthik R"><h3>Karthik R</h3><p>Assistant Chef</p></article>
<article class="staff-card"><img src="https://i.pravatar.cc/180?img=44" alt="Divya M"><h3>Divya M</h3><p>Customer Relations</p></article>
<article class="staff-card"><img src="https://i.pravatar.cc/180?img=14" alt="Rahul V"><h3>Rahul V</h3><p>Cashier</p></article>
<article class="staff-card"><img src="https://i.pravatar.cc/180?img=45" alt="Meena K"><h3>Meena K</h3><p>Service Supervisor</p></article>
</main><footer>© <span id="year"></span> Green Bite Restaurant | Designed by Abi Ram</footer>
<script src="script.js"></script></body></html>
```
```
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Green Bite Restaurant</title>
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
<header>
    <div class="brand">GREEN <span>BITE</span></div>
    <nav>
        <a href="/">Home</a>
        <a href="/menu/">Menu</a>
        <a href="/administration/">Administration</a>
        <a href="/contact/">Contact Us</a>
    </nav>
</header>
{% block content %}{% endblock %}
<footer>© 2026 Green Bite Restaurant | Designed by Abi Ram</footer>
</body>
</html>
```
```
<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Green Bite Restaurant</title>
<link rel="stylesheet" href="style.css"></head><body><header class="site-header">
  <a class="logo" href="index.html">GREEN <span>BITE</span></a>
  <nav>
    <a href="index.html">Home</a>
    <a href="menu.html">Menu</a>
    <a href="administration.html">Administration</a>
    <a href="contact.html">Contact Us</a>
  </nav>
</header>
<section class="page-title"><h1>Contact Us</h1><p>We would love to hear from you</p></section>
<main class="contact-box">
<div><h2>Visit Our Restaurant</h2><p>12, Main Road, Chennai, Tamil Nadu, India - 600001</p></div>
<div><h2>Call Us</h2><p>+91 98765 43210</p></div>
<div><h2>Email</h2><p>greenbite@example.com</p></div>
<div><h2>Opening Hours</h2><p>Monday - Sunday: 10:00 AM - 10:00 PM</p></div>
</main><footer>© <span id="year"></span> Green Bite Restaurant | Designed by Abi Ram</footer>
<script src="script.js"></script></body></html>
```
```
{% extends "base.html" %}
{% block content %}
<section class="hero">
    <div class="hero-text">
        <p class="tag">FRESH • TASTY • HEALTHY</p>
        <h1>Good Food.<br><span>Good Mood.</span></h1>
        <p>Enjoy fresh and delicious food made with love.</p>
        <a class="btn" href="/menu/">Explore Our Menu</a>
    </div>
</section>
<section class="welcome">
    <h2>Welcome to Green Bite</h2>
    <p>We serve tasty food prepared with fresh ingredients. Visit us with your family and friends.</p>
    <div class="features">
        <div><b>Fresh Food</b><p>Fresh ingredients every day.</p></div>
        <div><b>Friendly Service</b><p>We care about every customer.</p></div>
        <div><b>Best Taste</b><p>Simple food with great taste.</p></div>
    </div>
</section>
{% endblock %}
```
```
<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Green Bite Restaurant</title>
<link rel="stylesheet" href="style.css"></head><body><header class="site-header">
  <a class="logo" href="index.html">GREEN <span>BITE</span></a>
  <nav>
    <a href="index.html">Home</a>
    <a href="menu.html">Menu</a>
    <a href="administration.html">Administration</a>
    <a href="contact.html">Contact Us</a>
  </nav>
</header>
<section class="hero"><div class="hero-content">
<p class="tag">FRESH • TASTY • HEALTHY</p><h1>Good Food.<br><span>Good Mood.</span></h1>
<p>Enjoy fresh and delicious food made with love.</p><a class="button" href="menu.html">Explore Our Menu</a>
</div></section>
<section class="welcome"><h2>Welcome to Green Bite</h2>
<p>We serve tasty food prepared with fresh ingredients. Visit us with your family and friends.</p>
<div class="features"><article><h3>Fresh Food</h3><p>Fresh ingredients every day.</p></article>
<article><h3>Friendly Service</h3><p>We care about every customer.</p></article>
<article><h3>Best Taste</h3><p>Simple food with great taste.</p></article></div></section>
<footer>© <span id="year"></span> Green Bite Restaurant | Designed by Abi Ram</footer>
<script src="script.js"></script></body></html>
```
```
<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Green Bite Restaurant</title>
<link rel="stylesheet" href="style.css"></head><body><header class="site-header">
  <a class="logo" href="index.html">GREEN <span>BITE</span></a>
  <nav>
    <a href="index.html">Home</a>
    <a href="menu.html">Menu</a>
    <a href="administration.html">Administration</a>
    <a href="contact.html">Contact Us</a>
  </nav>
</header>
<section class="page-title"><h1>Our Menu</h1><p>Fresh and tasty choices for everyone</p></section>
<main class="food-grid">
<article class="food-card"><div class="food-emoji">🍕</div><h3>Margherita Pizza</h3><p>Fresh tomato, cheese and basil</p><b>₹180</b></article>
<article class="food-card"><div class="food-emoji">🍔</div><h3>Veg Burger</h3><p>Vegetable patty with fresh lettuce</p><b>₹120</b></article>
<article class="food-card"><div class="food-emoji">🌯</div><h3>Paneer Wrap</h3><p>Paneer, onion and mint sauce</p><b>₹150</b></article>
<article class="food-card"><div class="food-emoji">🥞</div><h3>Masala Dosa</h3><p>Crispy dosa served with sambar</p><b>₹90</b></article>
<article class="food-card"><div class="food-emoji">🍚</div><h3>Veg Fried Rice</h3><p>Rice tossed with fresh vegetables</p><b>₹140</b></article>
<article class="food-card"><div class="food-emoji">🍝</div><h3>White Sauce Pasta</h3><p>Creamy pasta with herbs</p><b>₹170</b></article>
<article class="food-card"><div class="food-emoji">🍟</div><h3>French Fries</h3><p>Crispy salted potato fries</p><b>₹80</b></article>
<article class="food-card"><div class="food-emoji">🧀</div><h3>Paneer Tikka</h3><p>Grilled paneer with spices</p><b>₹190</b></article>
<article class="food-card"><div class="food-emoji">🥪</div><h3>Club Sandwich</h3><p>Three-layer vegetable sandwich</p><b>₹130</b></article>
<article class="food-card"><div class="food-emoji">🍲</div><h3>Mushroom Soup</h3><p>Warm and creamy mushroom soup</p><b>₹100</b></article>
<article class="food-card"><div class="food-emoji">🍫</div><h3>Chocolate Brownie</h3><p>Soft chocolate brownie</p><b>₹110</b></article>
<article class="food-card"><div class="food-emoji">🍋</div><h3>Fresh Lime Juice</h3><p>Fresh lime with a little mint</p><b>₹60</b></article>
</main><footer>© <span id="year"></span> Green Bite Restaurant | Designed by Abi Ram</footer>
<script src="script.js"></script></body></html>
```

## OUTPUT:
<img width="1337" height="897" alt="image" src="https://github.com/user-attachments/assets/82a0e4fe-b2a8-4fdc-9d21-e9bc081cb332" />


## RESULT:
The program for designing static Restaurant website using HTML and CSS is completed successfully.
