from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Products , Review
from .serializer import ProductSerializer , ProductListSerializer , ReviewSerializer
from rest_framework.request import Request
from rest_framework.views import APIView
from rest_framework import status
from django.http import Http404
from rest_framework import mixins
from rest_framework import generics
from rest_framework.pagination import LimitOffsetPagination
from .Pagination import ProductPagination
from django.db.models import Q

"""
# Function Base view 

@api_view(['GET'])
def products(request):
    products = Products.objects.all()
    prod_list = list(products.values())
    

    return Response(prod_list)

"""

#Class base views 
class AllProducts (APIView) :

    pagination_class = ProductPagination 

    def get(self , request) :

        category = request.query_params.get('category')
        max_price = request.query_params.get('max-price')
        search_query = request.query_params.get('search')
        ordering = request.query_params.get('ordering')

        queryset = Products.objects.all()

        if category : 
            queryset=Products.objects.filter(catogery__iexact = category)
        
        if max_price:
            queryset = Products.objects.filter(price__lte = max_price)

        if search_query :
            queryset = queryset.filter(
                Q(name__icontains = search_query) | Q(discription__icontains = search_query)
            )

        if ordering :
            queryset = queryset.order_by(ordering)

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset , request )        
        serializer = ProductListSerializer(page , many = True)

        return paginator.get_paginated_response(serializer.data)
    
    def post(self , request):
        serializer = ProductListSerializer(data = request.data)
        if serializer.is_valid() :
            serializer.save()
            return Response (serializer.data , status= status.HTTP_201_CREATED)
        return Response (serializer.errors , status = status.HTTP_400_BAD_REQUEST)

class Crud_product(APIView) :

    def get_prod(self , pk):
        
        try : 
            product = Products.objects.get(id = pk)
            return product

        except Products.DoesNotExist :
            return Http404

    def get(self , request , pk):

        products = self.get_prod(pk)

        serializer = ProductSerializer(products)

        return Response (serializer.data , status=200)

    """
    def post(self , request):
        serializer = ProductSerializer(data = request.data)
        if serializer.is_valid() :
            serializer.save()
            return Response (serializer.data , status= status.HTTP_201_CREATED)
        return Response (serializer.errors , status = status.HTTP_400_BAD_REQUEST)
    """
    
    def delete(self , request , pk ):
        
        product = self.get_prod(pk)
        
        product.delete()
        return Response ({'message' : "Success!"} , status=status.HTTP_204_NO_CONTENT)
    
    def put (self , request , pk ):

        product = request.data
        prod = self.get_prod(pk)
        
        serializer = ProductSerializer(prod , data = product)
        if serializer.is_valid() :
            serializer.save()
            return Response(serializer.data , status=status.HTTP_200_OK)
        
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

"""

#Mixins 
class Crud_product (
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin , 
    mixins.DestroyModelMixin,
    generics.GenericAPIView):


    queryset = Products.objects.all()
    serializer_class = ProductSerializer

    def get(self , request , *args , **kwargs):
        return self.retrieve(request , *args , **kwargs )
    
    def put (self , request  , *args , **kwargs):
        return self.update(request , *args , **kwargs )

    def delete(self , request , *args , **kwargs ):
        return self.destroy(request , *args , **kwargs ) 
    
class Cr_product(mixins.ListModelMixin , mixins.CreateModelMixin , generics.GenericAPIView):

    queryset = Products.objects.all()
    serializer_class = ProductSerializer

    def get (self , request ):
        return self.list(request)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    
"""
#Generics 
class Reviews (generics.RetrieveUpdateDestroyAPIView) :
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

class Create_List_Reviews (generics.ListCreateAPIView) :
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer