from django.shortcuts import render, redirect
# , redirect
# from django.contrib.auth.models import User
# from django.contrib.auth import login
# from django.contrib.auth import authenticate

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the Home Page!")

def about(request):
    return HttpResponse("This is the About Page.")

# def signup(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST['email']
#         password = request.POST['password']

#         if User.objects.filter(username=username).exists():
#             return render(request, 'signup.html', {'error': 'Username already exists'})
#         if User.objects.filter(email=email).exists():
#             return render(request, 'signup.html', {'error': 'Email already registered'})

#         user = User.objects.create_user(username=username, email=email, password=password)
#         user.save()
#         login(request, user)
#         return redirect('index')  # Redirect to the home page

#     return render(request, 'signup.html')


# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             login(request, user)
#             return redirect('index')  # Redirect to the home page
#         else:
#             return render(request, 'login.html', {'error': 'Invalid credentials'})

#     return render(request, 'login.html')


# def index(request):
#     return render(request, 'index.html')

from .models import Menu
# from .models import Reservation
# from .forms import ReservationForm

def index(request):
    menu_items = Menu.objects.all()
    return render(request, 'index.html', {'menu_items': menu_items})   

def signup(request):
    return render(request, 'signup.html')  # Renders the signup page

def login_view(request):
    return render(request, 'login.html')  # Renders the login page

def about_view(request):
    return render(request, 'about.html')  # Render about.html

def book_view(request):
    return render(request, 'book.html')   # Render book.html

def cart_view(request):
    return render(request, 'cart.html')   # Render cart.html

def menu_view(request):
    menu_items = Menu.objects.all()
    return render(request, 'menu.html', {'menu_items': menu_items})   # Render cart.html

def order_complete(request):
    return render(request, 'orderComplete.html')   # Render cart.html
# def reservation_list(request):
#     reservations = Reservation.objects.all()
#     return render(request, 'reservation_list.html', {'reservations': reservations})

# def create_reservation(request):
#     if request.method == 'POST':
#         form = ReservationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('reservation_list')  # Redirect to the reservation list page
#     else:
#         form = ReservationForm()
#     return render(request, 'create_reservation.html', {'form': form})


from django.contrib.auth.models import User
from django.contrib import messages

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully!")
        return redirect('login')
    return render(request, 'signup.html')


from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Invalid credentials.")
            return redirect('login')
    return render(request, 'index.html')


def profile_view(request):
    USER = User.objects.all()
    return render(request, 'userProfile.html')

# from django.contrib import messages
# from django.shortcuts import render, redirect
# from .models import User, Customer  # Import your models
# from django.contrib.auth.decorators import login_required
# from .models import Customer
# def signup(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         name = request.POST.get("name")
#         phone = request.POST.get("phone")
#         email = request.POST.get("email")
#         gender = request.POST.get("gender")
#         address = request.POST.get("address")
#         password = request.POST.get("password")

#         # Create user without hashing the password
#         user = User(UserName=username, Name=name, PhoneNumber=phone, Email=email, Gender=gender, Address=address, Password=password)
#         user.save()

#         # Create customer profile
#         customer = Customer(UserID=user, NumberOrders=0)
#         customer.save()

#         return redirect("login")  # Redirect to login after signup
#     return render(request, "signup.html")

# def login(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         try:
#             user = User.objects.get(UserName=username)
#             if user.Password == password:  # Plain text password check
#                 request.session["user_id"] = user.UserID  # Store user in session
#                 return redirect("index")
#             else:
#                 return render(request, "login.html", {"error": "Invalid credentials"})
#         except User.DoesNotExist:
#             return render(request, "login.html", {"error": "User does not exist"})

#     return render(request, "login.html")

# def profile_view(request):
#     user_id = request.session.get("user_id")
#     # if not user_id:
#     #     return redirect("login")  # Redirect to login if not logged in

#     try:
#         user = User.objects.get(UserID=user_id)  # Fetch the User object
#         customer = Customer.objects.get(UserID=user)  # Fetch the Customer object
#     except User.DoesNotExist:
#         messages.error(request, "User does not exist.")
#         return redirect("login")
#     except Customer.DoesNotExist:
#         messages.error(request, "Customer profile not found.")
#         return redirect("login")