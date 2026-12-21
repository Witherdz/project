from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from djan.contrib.auth import authanticate, login
from django.http import HttpResponse
from django.middleware.csrf import get_token

from .models import Product
from .Serializer import ProductSerializer


    class ShoeViewSet(ModelViewSet):
        queryset = Shoe.objects.all()
        serializer_class = ShoeSerializer
        permission_classes = [IsAuthenticatedOrReadOnly]
        
        shoes = Shoe.objects.all()
        serializer = ShoeSerializer(shoes, many=True)
        return Response(serializer.data)

#@api_view(['GET'])
#permission_classes([IsAuthenticated])
#def list_shoes(request):
    #shoes = Shoe.objects.all()
    #serializer = ProductSerializer(Product.objects.all(), many=True)
    #return Response(serializer.data)


#@api_view(['POST'])
#def create_product(request):
    #serializer = ProductSerializer(data=request.data)
    #if serializer.is_valid():
        #serializer.save()
        #return Response(serializer.data, status=201)
    #return Response(serializer.errors, status=400)


#@api_view(['PUT', 'PATCH'])
#@permission_classes([IsAuthenticated, IsAdminUser])
#def update_product(request, id):
    #try:
        #product = Product.objects.get(id=id)
    #except Product.DoesNotExist:
        #return Response({'detail': 'Product not found.'}, status=404)

    #serializer = ProductSerializer(
        #product,
        #data=request.data,
        #partial=request.method == 'PATCH',
    #)
    #if serializer.is_valid():
        #serializer.save()
        #return Response(serializer.data)
    #return Response(serializer.errors, status=400)


#@api_view(['DELETE'])
#@permission_classes([IsAuthenticated, IsAdminUser])
#def delete_product(request, id):
    #try:
        #product = Product.objects.get(id=id)
    #except Product.DoesNotExist:
        #return Response({'detail': 'Product not found.'}, status=404)

    #product.delete()
    #return Response(status=204)


def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return HttpResponse('Logged in')
        else:
            return HttpResponse('Invalid credentials')

    csrf_token = get_token(request)

    return HttpResponse(f"""
        <html>
        <body>
            <h2>Login</h2>

            <form method="post">
                <input type='hidden' name='csrfmiddlewaretoken' value='{csrf_token}'>

                <input type="text" name='username' placeholder='Username'><br><br>

                <input type="password" name='password' placeholder='Password'><br><br>

                <button type='submit'>Login</button>
            </form>

        </body>
        </html>
    """)
