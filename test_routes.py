import unittest
import logging
from flask_api import status
from tests.factories import ProductFactory  

BASE_URL = "/products"

class TestProductRoutes(unittest.TestCase):
 

    def test_query_by_availability(self):
        
        products = self._create_products(10)

        available_products = [p for p in products if p.available is True]
        unavailable_products = [p for p in products if p.available is False]

        available_count = len(available_products)
        unavailable_count = len(unavailable_products)

        logging.debug("Available Products [%d]: %s", available_count, available_products)
        logging.debug("Unavailable Products [%d]: %s", unavailable_count, unavailable_products)

        response = self.client.get(BASE_URL, query_string="available=true")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = response.get_json()
        self.assertEqual(len(data), available_count)

     
        for product in data:
            self.assertEqual(product["available"], True)

        response = self.client.get(BASE_URL, query_string="available=false")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = response.get_json()
        self.assertEqual(len(data), unavailable_count)

        for product in data:
            self.assertEqual(product["available"], False)
