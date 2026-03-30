from django.http import JsonResponse
from django.db import transaction
from .models import Bill, BillItem, Inventory
import json
from ims_logger import ims_logger

logger = ims_logger.get_logger("ims")

def generate_bill(request):
    if request.method != 'POST':
        logger.error("invalid request method")
        return JsonResponse({'message': 'request method not allowed'}, status=400)
    
    body_unicode = request.body.decode('utf-8')
    data = json.loads(body_unicode)
    
    client_name = data.get('clientName')
    mobile = data.get('mobile')
    address = data.get('address')
    items = data.get('items')  
    
    if not client_name or not mobile or not address or not items or not len(items) > 0:
        logger.error("missing parameters")
        return JsonResponse({'message': 'Missing or invalid parameters'}, status=400)
    else:
        try:
            with transaction.atomic():
                bill = Bill.objects.create(
                    client_name=client_name,
                    mobile=mobile,
                    address=address,
                )
                for item in items:
                    inventory_item = Inventory.objects.filter(pk=item["id"]).first() 
                    if not inventory_item:
                        logger.info("item not found" + str(item["id"]))
                        return JsonResponse({'message': 'Missing or invalid parameters'}, status=400)
                
                    bill_item = BillItem.objects.create(
                        bill=bill,
                        inventory_item=inventory_item,
                        quantity=item["quantity"],
                    )
                
                logger.info("bill generated successfully")
                return JsonResponse({'message': 'Bill generated successfully'}, status=201)
        except Exception as e:
            print(e)
            logger.error("failed to create bill")
            return JsonResponse({'message': 'Failed to create'}, status=400)
    
def fetch_bill_details(request, bill_id):
    if request.method != 'GET':
        logger.error("invalid request method")
        return JsonResponse({'message': 'request method not allowed'}, status=400)

    try:
        bill = Bill.objects.get(pk=bill_id)
    except (ValueError, Bill.DoesNotExist):
        logger.error("bill id not found" + str(bill_id))
        return JsonResponse({'message': 'Invalid bill ID'}, status=404)

    bill_data = {
        'id': bill.id,
        'client_name': bill.client_name,
        'mobile': bill.mobile,
        'address': bill.address,
        'total_amount': str(bill.total_amount),
        'bill_items': [],
    }

    bill_items = BillItem.objects.filter(bill=bill)
    for item in bill_items:
        bill_data['bill_items'].append({
            'id': item.id,
            'inventory_item': {
                'id': item.inventory_item.id,
                'brand': item.inventory_item.brand,
                'model': item.inventory_item.model,
                'size': item.inventory_item.size,
                'price': str(item.inventory_item.price),
            },
            'quantity': item.quantity,
            'amount': str(item.amount),
        })

    logger.info("fetched bill details successfully")
    return JsonResponse(bill_data, status=200)

def fetch_bills(request):
    if request.method != 'GET':
        logger.error("invalid request method")
        return JsonResponse({'message': 'request method not allowed'}, status=400)

    bills = Bill.objects.all()
    res = []
    
    for bill in bills:
        bill_data = {
            'id': bill.id,
            'client_name': bill.client_name,
            'mobile': bill.mobile,
            'address': bill.address,
            'total_amount': str(bill.total_amount),
            'bill_items': [],
        }

        bill_items = BillItem.objects.filter(bill=bill)
        for item in bill_items:
            bill_data['bill_items'].append({
                'id': item.id,
                'brand': item.inventory_item.brand,
                'model': item.inventory_item.model,
                'size': item.inventory_item.size,
                'quantity': item.quantity,
                'price': str(item.inventory_item.price),
                'amount': str(item.amount),
            })
        bill_data['count'] = len(bill_items)
        res.append(bill_data)

    logger.info("fetched bill successfully")
    return JsonResponse(res,  safe=False, status=200)

