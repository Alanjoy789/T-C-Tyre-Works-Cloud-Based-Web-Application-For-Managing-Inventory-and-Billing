from django.shortcuts import HttpResponse
from django.http import JsonResponse
from faker import Faker
from inventory.models import Inventory  # Replace with your app's name

def hello_world(request):

    # Create a Faker instance
    fake = Faker()

    # Define how many dummy tires to create
    num_tires = 10

    # Loop and create dummy tires
    for _ in range(num_tires):
        brand = fake.company()
        model = fake.word() + " " + fake.word()  # Generate random model name
        size = fake.random_element(["225/60R17", "205/55R16", "235/70R18"])  # Predefined sizes
        quantity = fake.random_int(min=1, max=10)  # Random quantity between 1 and 10
        price = 50 # Random price with rupee symbol

        tire = Inventory(brand=brand, model=model, size=size, stock=quantity, price=price)
        tire.save()

    print(f"Created {num_tires} dummy tires")
    data = { "name":"Allen", "age": 23 }
    return JsonResponse(data, safe=False)
