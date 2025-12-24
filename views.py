# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .behavior_engine import get_behavior

class ProductAPI(APIView):
    def get(self, request):
        behavior = get_behavior("product_api", "response_limit")

        limit = behavior.get("max_items", 10)
        message = behavior.get("message", "")

        data = [{"id": i, "name": f"Product {i}"} for i in range(limit)]

        return Response({
            "message": message,
            "count": len(data),
            "data": data
        })
