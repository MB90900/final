from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .serializers import UserSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):

#user jadid

    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()

        return Response({"message": "User created! "})
    return Response(serializer.errors)



