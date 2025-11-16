# listings/management/commands/seed.py

from django.core.management.base import BaseCommand
from listings.models import Listing
from django.contrib.auth import get_user_model
import random

User = get_user_model()


class Command(BaseCommand):
    help = "Seeds the database with sample listings"

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting database seeding...")

        # Create or reuse a demo host user
        user, created = User.objects.get_or_create(
            email="demo_host@example.com",
            defaults={
                "username": "demohost",
                "first_name": "Demo",
                "last_name": "Host"
            }
        )

        # Sample listings
        sample_listings = [
            {"title": "Beachfront Villa", "location": "Cape Coast", "price_per_night": 450},
            {"title": "Luxury Apartment", "location": "Accra", "price_per_night": 320},
            {"title": "Mountain Cabin", "location": "Aburi", "price_per_night": 250},
            {"title": "City Studio", "location": "Kumasi", "price_per_night": 150},
        ]

        for listing in sample_listings:
            Listing.objects.create(
                host=user,
                title=listing["title"],
                description=f"A beautiful {listing['title'].lower()} perfect for short stays.",
                location=listing["location"],
                price_per_night=listing["price_per_night"],
            )

        self.stdout.write(self.style.SUCCESS("Database seeding completed successfully!"))
