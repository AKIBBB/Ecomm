# import requests
# from django.core.management import BaseCommand
# from product.models import Category, Product
# from django.utils.text import slugify
# class Command(BaseCommand):
#     def handle(self, *args, **options):
#         response=requests.get("https://fakestoreapi.com/products").json()
#         for product in response:
#             category, _ = Category.objects.get_or_create(
#                 title=product['category'],
#                 slug=slugify(product['category']),
#                 featured=True
#             )
#             product.object.create(
#                 Category=category,
#                 title=product['title'],
#                 slug=slugify(product['title']),
#                 price=product['price'],
#                 thumbnail=product['image'],
#                 description=product['description']
#             )

#         print('insertion complete')



import requests
from django.core.management.base import BaseCommand
from product.models import Category, Product
from django.utils.text import slugify


class Command(BaseCommand):
    def handle(self, *args, **options):
        response = requests.get("https://fakestoreapi.com/products").json()

        for product in response:
            category, _ = Category.objects.get_or_create(
                title=product["category"],
                slug=slugify(product["category"]),
                defaults={
                    "featured": True,
                },
            )

            Product.objects.create(
                Category=category,
                title=product["title"],
                slug=slugify(product["title"]),
                featured=False,
                price=product["price"],
                thumbnail=product["image"],
                description=product["description"],
            )

        self.stdout.write(
            self.style.SUCCESS("Insertion completed successfully.")
        )