
from .models import Products , Review
from  rest_framework import serializers

class ProductListSerializer (serializers.ModelSerializer) :
    class Meta :
        model = Products
        fields = ['id' , 'name' , 'price' , 'catogery' , 'discription']

class ReviewSerializer(serializers.ModelSerializer) :

    rating = serializers.IntegerField(min_value =1 , max_value =5)
    class Meta :
        model = Review
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):

    reviews = ReviewSerializer(many = True , read_only = True)
    class Meta : 
        model = Products
        fields = '__all__'


"""

class ProductSerializer(serializers.Serializer) :
    #id = serializers.IntegerField()
    name = serializers.CharField(max_length = 150 )
    price = serializers.FloatField()
    catogery = serializers.CharField(max_length = 150 )
    discription = serializers.CharField()

"""