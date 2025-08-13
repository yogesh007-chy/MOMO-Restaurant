from django.shortcuts import render,redirect
import requests
import json
from core.models import Order

# Create your views here.

def initkhalti(request,id):
    data=Order.objects.get(id=id)

    url = "https://dev.khalti.com/api/v2/epayment/initiate/"

    payload = json.dumps({
        "return_url": "http://example.com/",
        "website_url": "https://example.com/",
        "amount": int(float(data.total))*100,
        "purchase_order_id": data.id,
        "purchase_order_name": data.product,
        "customer_info": {
        "name": request.user.username,
        "email": request.user.email,
        "phone": request.user.profile.phone
        }
    })
    headers = {
        'Authorization': 'key 0310f19561a142208b428607ec93c746',
        'Content-Type': 'application/json',
    }

    response = requests.request("POST", url, headers=headers, data=payload)

    print(response.text)
    payment_url=json.loads(response.text)['payment_url']
    return redirect(payment_url)