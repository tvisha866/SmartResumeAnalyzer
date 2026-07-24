from django.contrib.auth import get_user_model, authenticate
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from rest_framework.authtoken.models import Token
import json
<<<<<<< HEAD

User = get_user_model()

=======
from django.contrib.auth.models import User

User = get_user_model()

@csrf_exempt
def change_password(request):

    if request.method != "POST":
        return JsonResponse({"error": "Invalid request"}, status=400)

    token = request.headers.get("Authorization")

    if not token:
        return JsonResponse({"error": "Token missing"}, status=401)

    token = token.replace("Token ", "")

    try:
        token_obj = Token.objects.get(key=token)
        user = token_obj.user
    except Token.DoesNotExist:
        return JsonResponse({"error": "Invalid Token"}, status=401)

    data = json.loads(request.body)

    if not user.check_password(data["old_password"]):
        return JsonResponse({"error": "Current password is incorrect"}, status=400)

    user.set_password(data["new_password"])
    user.save()

    return JsonResponse({"message": "Password changed successfully"})
>>>>>>> main

@csrf_exempt
def login_user(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    data = json.loads(request.body)
    email = data.get("email")
    password = data.get("password")

    existing = User.objects.filter(email=email).first()
    if existing is None:
        return JsonResponse({"error": "User not found"}, status=404)

<<<<<<< HEAD
    user = authenticate(username=existing.username, password=password)
=======
    user = authenticate(
        username=email,
        password=password
    )
>>>>>>> main
    if user is None:
        return JsonResponse({"error": "Incorrect password"}, status=401)

    token, _ = Token.objects.get_or_create(user=user)
    return JsonResponse({
        "message": "Login Successful",
        "token": token.key,
        "user": {"id": user.pk, "username": user.username, "email": user.email},
    })


@csrf_exempt
def register_user(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    data = json.loads(request.body)
    password = data.get("password")
    email = data.get("email", "")
    username = data.get("username") or (email.split("@")[0] if email else None)

    if not username or not password:
        return JsonResponse({"error": "email/username and password required"}, status=400)
    if email and User.objects.filter(email=email).exists():
        return JsonResponse({"error": "Email already registered"}, status=400)

    # If the auto-derived username is taken, make it unique
    base_username = username
    suffix = 1
    while User.objects.filter(username=username).exists():
        username = f"{base_username}{suffix}"
        suffix += 1

<<<<<<< HEAD
    user = User.objects.create_user(username=username, password=password, email=email)
=======
    user = User.objects.create_user(
    username=email,
    email=email,
    password=password
)
>>>>>>> main
    token, _ = Token.objects.get_or_create(user=user)
    return JsonResponse({
        "message": "Registration Successful",
        "token": token.key,
        "username": user.username,
        "user_id": user.pk,
    })


def profile(request):
    return JsonResponse({"message": "User Profile API"})