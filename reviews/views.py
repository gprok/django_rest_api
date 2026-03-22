from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Review 
from .serializers import ReviewSerializer

class ReviewListCreateView(generics.ListCreateAPIView):
    """
    GET     /api/reviews/ - list all reviews
    POST    /api/reviews/ - create a new review
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]


class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET     /api/reviews/<id>/ - retrieve a review
    PUT     /api/reviews/<id>/ - full update
    PATCH   /api/reviews/<id>/ - partially update
    DELETE  /api/reviews/<id>/ - delete
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]




