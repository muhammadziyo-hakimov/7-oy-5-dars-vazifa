from django.shortcuts import render, get_object_or_404

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Movie, Product
from .serializers import MovieSerializer, ProductSerializer


class MovieAPIView(APIView):
    def get(self, request):
        movies = Movie.objects.all()
        movies = MovieSerializer(movies, many=True)

        return Response(movies.data)
    
    def post(self, request):
        if request.data:
            movie = MovieSerializer(data=request.data)
            if movie.is_valid():
                movie.save()

                return Response({'message':'Movie Created!'}, status=status.HTTP_201_CREATED)
            return Response(movie.errors)
        
        return Response({'message':'No data!'}, status=status.HTTP_204_NO_CONTENT)
    

class MovieEditAPIView(APIView):
    def get(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        movie = MovieSerializer(movie)

        return Response(movie.data)

    def put(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        movie = MovieSerializer(movie, data=request.data, partial=True)
        if movie.is_valid():
            movie.save()
            return Response({'message':'Movie Updated!'}, status=status.HTTP_200_OK)
        return Response(movie.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    
    def delete(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        movie.delete()

        return Response({"message":"Movie Deleted!"}, status=status.HTTP_200_OK)
    



class ProductAPIView(APIView):
    def get(self, request):
        prods = Product.objects.all()
        prods = ProductSerializer(prods, many=True)

        return Response(prods.data)

    def post(self, request):
        if request.data:
            prod = ProductSerializer(data=request.data)
            if prod.is_valid():
                prod.save()

                return Response({'message':'Product Created!'}, status=status.HTTP_201_CREATED)
            return Response(prod.errors)
        
        return Response({'message':'No data!'}, status=status.HTTP_204_NO_CONTENT)

class ProductEditAPIView(APIView):
    def get(self, request, pk):
        prod = get_object_or_404(Product, pk=pk)
        prod = ProductSerializer(prod)

        return Response(prod.data)

    def put(self, request, pk):
        prod = get_object_or_404(Product, pk=pk)
        prod = ProductSerializer(prod, data=request.data, partial=True)
        if prod.is_valid():
            prod.save()
            return Response({'message':'Product Updated!'}, status=status.HTTP_200_OK)
        return Response(prod.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    
    def delete(self, request, pk):
        prod = get_object_or_404(Product, pk=pk)
        prod.delete()

        return Response({"message":"Product Deleted!"}, status=status.HTTP_200_OK)
  
