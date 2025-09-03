from concurrent.futures import process
import requests 
import os


BASE_URL = "https://world.openfoodfacts.net"

# gain access tokens to OpenFoodFacts API

def authenticate_user():
    try:

        #create a request payload and send it to the OpenFoodFacts API
        url = f"{BASE_URL}/api/v2/auth"
        payload = {
            "username": os.environ.get("OPENFOODFACTS_USERNAME"),
            "password": os.environ.get("OPENFOODFACTS_PASSWORD")
        }
        response = requests.post(url, json=payload)

        if response.status_code != 200:
            raise Exception(f"Failed to authenticate: {response.status_code} - {response.text}")
        
        
        #add some code here later that will save the tokens to the db

        return 200
    except Exception as e:
        print(f"OpenFoodFacts-services-authenticate_user: {e}")
        return {"error": str(e)}

    
def get_product_details_barcode(barcode):
    try:
        url = f"{BASE_URL}/api/v2/product/{barcode}"
        response = requests.get(url)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch product details: {response.status_code} - {response.text}")

        return response.json()
    except Exception as e:
        print(f"OpenFoodFacts-services-get_product_details_barcode: {e}")
        return {"error": str(e)}
    
def get_product_details_search(
        search_term
):
    try:
        url = f"{BASE_URL}/cgi/search.pl"
        params = {
            "search_terms": search_term,
            "search_simple": 1,
            "action": "process",
            "json": 1
        }
        response = requests.get(url, params=params)

        if response.status_code != 200:
            raise Exception(f"Failed to fetch product details: {response.status_code} - {response.text}")

        return response.json()
    except Exception as e:
        print(f"OpenFoodFacts-services-get_product_details_search: {e}")
        return {"error": str(e)}