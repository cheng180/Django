from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .models import Profile

# 注册视图（无需检查重复）
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        # 密码检查
        if password != password2:
            messages.error(request, "两次密码不一致")
            return render(request, "register.html")

        # 创建用户
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
        except Exception as e:
            messages.error(request, f"创建用户失败: {e}")
            return render(request, "register.html")

        # 创建 Profile
        profile, created = Profile.objects.get_or_create(user=user)

        # 发送测试邮件（内容 666）
        try:
            send_mail(
                subject="测试邮件",
                message="666",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user.email],
                fail_silently=False,
            )
            messages.success(request, "注册成功！测试邮件已发送，请查看邮箱。")
        except Exception as e:
            messages.error(request, f"注册成功，但邮件发送失败: {e}")

        return redirect("login")

    return render(request, "register.html")


# 登录视图
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "用户名或密码错误")

    return render(request, "login.html")


# 登出视图
def logout_view(request):
    logout(request)
    return redirect("login")


# 登录后主页
@login_required(login_url="login")
def home(request):
    return render(request, "home.html")
