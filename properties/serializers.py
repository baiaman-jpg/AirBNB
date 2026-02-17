from rest_framework import serializers
from .models import User, Amenity, Property, PropertyImage, Booking, Review


class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = "__all__"


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = "__al__"


class PropertySerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    reviews_count = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ('title','description','price_per_night',
                  'city','address','bedrooms','bathrooms','max_guests')
    def get_average_rating(self, obj):
        return obj.average_rating
    def get_reviews_count(self, obj):
        return obj.reviews_count

class BookingSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    property = PropertySerializer(read_only=True)

    class Meta:
        model = Booking
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"
