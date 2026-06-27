from django.urls import path
# from watchlist_app.api.views import movie_list, movie_details

from watchlist_app.api.views import MoviewListAV, MovieDetailsAV

""" 
urlpatterns = [
    path('list/', movie_list, name="movie-list" ),
    path('<int:pk>', movie_details, name="movie-detail"),
]

"""
urlpatterns = [
    path('list/', MoviewListAV.as_view(), name="movie-list" ),
    path('<int:pk>', MovieDetailsAV.as_view(), name="movie-detail"),
]