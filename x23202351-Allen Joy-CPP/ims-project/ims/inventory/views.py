from django.http import JsonResponse
import json
from .models import Inventory
from ims_logger import ims_logger

logger = ims_logger.get_logger("ims")

def update_stock(request):
    body_unicode = request.body.decode('utf-8')
    data = json.loads(body_unicode)
    
    item_id = data.get('id')
    stock = int(data.get('stock'))
    
    try:
        inventory_item = Inventory.objects.get(pk=item_id)
        inventory_item.stock = inventory_item.stock + stock
        inventory_item.save()
        logger.info('update stock success')
        return JsonResponse({'message': 'update stock success'}, status=200)
    except (ValueError, Inventory.DoesNotExist):
        logger.error('invalid item id')
        return JsonResponse({'message': 'Invalid item id'}, status=404)
    
    
def fetch_inventory(request):
    inventory = Inventory.objects.filter(stock__gt=0)
    
    inventory_data = []
    for item in inventory:
        inventory_dict = {
        'id': item.id,
        'brand': item.brand,
        'model': item.model,
        'size': item.size,
        'stock': item.stock,
        'price': item.price,
        }
        inventory_data.append(inventory_dict)
    
    logger.info("fetching inventory successful")
    return JsonResponse(inventory_data, safe=False)

def add_to_inventory(request):
    if request.method != 'POST':
        logger.error("invalid request method")
        return JsonResponse({'message': 'request method not allowed'}, status=400)

    body_unicode = request.body.decode('utf-8')
    data = json.loads(body_unicode)
    
    brand = data.get('brand')
    model = data.get('model')
    size = data.get('size')
    stock = int(data.get('stock', 0))
    price = float(data.get('price', 0.00))
    category = data.get('category', "tyre")  
    
    if not brand or not model or not size:
        logger.error("missing parameters")
        return JsonResponse({'message': 'Missing or invalid parameters'}, status=400)
    else:
        item = Inventory(brand=brand, model=model, size=size, stock=stock, price=price, category=category)
        item.save()
        logger.info("item created successfully")
        return JsonResponse({'message': 'Item created successfully'}, status=201)
    
    