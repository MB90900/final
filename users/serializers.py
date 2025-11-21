from django.contrib.auth.models import User
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    class Meta:

        #age filde dge bara sabte nam khastam bezaram inja base felan

        model = User
        fields = ['id', 'username', 'password']

        #bara inke pass neshon nade to api
        extra_kwargs = {
            'password': {'write_only': True}
        }


#user jadid ba ramze
    def create(self, validated_data):


        user = User.objects.create_user(username=validated_data['username'],
                                        password=validated_data['password'])
        return user