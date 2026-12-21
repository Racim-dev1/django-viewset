from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Product
from .serializer import ProductSerializer
from django.contrib.auth import authenticate, get_user_model, login
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated, IsAuthenticatedOrReadOnly
# from rest_framework.viewsets import ModelViewSet


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    permission_classes = [IsAuthenticatedOrReadOnly]

# @api_view(['GET'])
# def get_product(request):
#     products = Product.objects.all()
#     serializer = ProductSerializer(products, many=True, context={'request': request})
#     return Response(serializer.data)


# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def create_product(request):
#     serializer = ProductSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=201)
#     return Response(serializer.errors, status=400)

# @api_view(['PUT'])
# @permission_classes([IsAuthenticated])
# def update_product(request, id):
#     try:
#         product = Product.objects.get(id=id)
#     except Product.DoesNotExist:
#         return Response(status=404)

#     serializer = ProductSerializer(product, data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors, status=400)

# @api_view(['DELETE'])
# @permission_classes([IsAdminUser])
# def delete_product(request, id):
#     try:
#         product = Product.objects.get(id=id)
#     except Product.DoesNotExist:
#         return Response(status=404)

#     product.delete()
#     return Response(status=204)

def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return render(request, 'shoes/login_success.html')
        else:
            return render(request, 'shoes/login.html', {'error': 'Invalid credentials'})

    return render(request, 'shoes/login.html')

def signup_view(request):
    context = {}

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')
        User = get_user_model()

        if not username or not email or not password:
            context['error'] = 'Please complete all fields.'
        elif password != password_confirm:
            context['error'] = 'Passwords do not match.'
        elif User.objects.filter(username=username).exists():
            context['error'] = 'This username is already taken.'
        else:
            try:
                candidate = User(username=username, email=email)
                validate_password(password, user=candidate)
            except ValidationError as error:
                context['error'] = ' '.join(error.messages)
            else:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                )
                login(request, user)
                return render(request, 'shoes/signup_success.html', {'username': username})

        context['username'] = username
        context['email'] = email

    return render(request, 'shoes/signup.html', context)