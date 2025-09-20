from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from recommend.recommender import ContentBasedRecommender

RECOMMENDER = ContentBasedRecommender(data_path="restodata_list.csv")

class RestoRecommendView(APIView):
    def get(self, request):
        resto_name = request.query_params.get("resto_name")
        top_n = int(request.query_params.get("top_n", 10))
        if not resto_name:
            return Response({"error": "resto_name parameter is required"}, status=status.HTTP_400_BAD_REQUEST)
        recommendations = RECOMMENDER.recommend(resto_name, top_n)
        return Response(recommendations, status=status.HTTP_200_OK)