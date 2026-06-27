from rest_framework.decorators import api_view
from rest_framework.response import Response

from watchlist_app.models import Movie
from watchlist_app.api.serializers import MovieSerilizer
from rest_framework import status

@api_view(['GET', 'POST'])
def movie_list(request):
    
    if request.method == 'GET':
        movies = Movie.objects.all()
        serilizer = MovieSerilizer(movies, many=True)
        return Response(serilizer.data)
    if request.method == 'POST':
        serilizer = MovieSerilizer(data = request.data)
        if serilizer.is_valid():
            serilizer.save()
            return Response(serilizer.data)
        else:
            return Response(serilizer.errors)

@api_view(['GET', 'PUT', 'DELETE'])
def movie_details(request, pk):
    
    if request.method == 'GET':
        try:
            movie = Movie.objects.get(pk = pk)
        except Movie.DoesNotExist:
            return Response({'Error': 'Movie not found'}, status=status.HTTP_404_NOT_FOUND)    
            
        
        
        
        serializer = MovieSerilizer(movie)
        return Response(serializer.data)
    
    if request.method == 'PUT':
        movie = Movie.objects.get(pk = pk)
        serilizer = MovieSerilizer(movie, data = request.data)
        if serilizer.is_valid():
            serilizer.save()
            return Response(serilizer.data)
        else:
            return Response(serilizer.errors)
            
    if request.method == 'DELETE':
        movie = Movie.objects.get(pk = pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        
    