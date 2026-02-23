from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

# Este serializador se usa para ver/editar el perfil (no muestra la contraseña)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'name', 'bio', 'disability_type')

# Este serializador es solo para registrarse
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'name', 'password')

    def create(self, validated_data):
        # Creamos el usuario encriptando su contraseña
        user = User.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password']
        )
        return user