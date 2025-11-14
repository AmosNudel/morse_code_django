from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .utils.game_handler import validate_input, convert_to_morse


@api_view(['POST'])
def convert_text(request):
    text = request.data.get('text')
    try:
        validated_text = validate_input(text)
        morse_text = convert_to_morse(validated_text)
        return Response({"morse_text": morse_text}, status=status.HTTP_200_OK)
    except ValueError as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)