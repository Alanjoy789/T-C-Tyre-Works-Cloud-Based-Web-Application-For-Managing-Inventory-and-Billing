from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
import json
from ims_logger import ims_logger

logger = ims_logger.get_logger("ims")

def signin(request):
    if request.method != 'POST':
        logger.error("invalid request method")
        return JsonResponse({'message': 'request method not allowed'}, status=400)

    body_unicode = request.body.decode('utf-8')
    data = json.loads(body_unicode)
    
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        logger.error("unauthorized")
        return JsonResponse({'message': 'Unauthorized'}, status=401)
    user = authenticate(request=request, username=username, password=password)
    if user is not None:
        login(request, user)
        logger.info("signin successful")
        return JsonResponse({'message': 'signin successful'}, status=200)
    else:
        logger.error("unauthorized")
        return JsonResponse({'message': 'Unauthorized'}, status=401)
    
def log_out(request):
    logout(request)
    logger.info("logout successful")
    return JsonResponse({'message': 'logout successful'}, status=401)