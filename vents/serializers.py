from rest_framework import serializers

from vents.models import Vent, List, Status, Order, Role, Profile, Characteristic, VentCharacteristics, ListItem, ListItemCharacteristics, OrderItem, OrderItemCharacteristics

class VentSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Vent
        fields = ['id', 'title', 'picture']

class CharacteristicSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Characteristic
        fields = ['id', 'title']

class VentCharacteristicsSerializer(serializers.ModelSerializer):

    vent = VentSerializer(read_only=True)
    characteristic = CharacteristicSerializer(read_only=True)

    class Meta: 
        model = VentCharacteristics
        fields = ['id', 'vent', 'characteristic']

class ListSerializer(serializers.ModelSerializer):

    class Meta: 
        model = List
        fields = ['id', 'user']

class ListCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = List
        fields = "__all__"

class ListItemSerializer(serializers.ModelSerializer):

    list = ListSerializer(read_only=True)
    vent = VentSerializer(read_only=True)

    class Meta: 
        model = ListItem
        fields = ['id', 'list', 'vent', 'quantity']

class ListItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListItem
        fields = "__all__"

class ListItemCharacteristicsSerializer(serializers.ModelSerializer):

    listItem = ListItemSerializer(read_only=True)
    characteristic = CharacteristicSerializer(read_only=True)

    class Meta: 
        model = ListItemCharacteristics
        fields = ['id', 'listItem', 'characteristic', 'value']

class ListItemCharacteristicsCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListItemCharacteristics
        fields = "__all__"

class StatusSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Status
        fields = ['id', 'title', 'level']

class OrderSerializer(serializers.ModelSerializer):

    status = StatusSerializer(read_only=True)

    class Meta: 
        model = Order
        fields = ['id', 'status', 'user', 'doc', 'task', 'comment', 'payment_receipt', 'created_at']

class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"

class OrderItemSerializer(serializers.ModelSerializer):

    order = OrderSerializer(read_only=True)
    vent = VentSerializer(read_only=True)

    class Meta: 
        model = OrderItem
        fields = ['id', 'order', 'vent', 'quantity']

class OrderItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = "__all__"

class OrderItemCharacteristicsSerializer(serializers.ModelSerializer):

    orderItem = OrderItemSerializer(read_only=True)
    characteristic = CharacteristicSerializer(read_only=True)

    class Meta: 
        model = OrderItemCharacteristics
        fields = ['id', 'orderItem', 'characteristic', 'value']

class OrderItemCharacteristicsCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItemCharacteristics
        fields = "__all__"

class RoleSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Role
        fields = ['id', 'level', 'title']

class ProfileSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(source='user.first_name', read_only=True)

    role = RoleSerializer(read_only=True)

    class Meta: 
        model = Profile
        fields = ['id', 'user', 'first_name', 'role', 'phone_number', 'verification_code', 'is_verificated']

class ProfileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "__all__"