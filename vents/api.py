from rest_framework.viewsets import GenericViewSet

from rest_framework import mixins, viewsets

from vents.models import Vent, List, Status, Order, Role, Profile, Characteristic, VentCharacteristics, ListItem, ListItemCharacteristics, OrderItem, OrderItemCharacteristics
from vents.serializers import VentSerializer, ListSerializer, StatusSerializer, OrderSerializer, RoleSerializer, ProfileSerializer, ListCreateSerializer, OrderCreateSerializer, ProfileCreateSerializer, CharacteristicSerializer, VentCharacteristicsSerializer, ListItemCharacteristicsSerializer, ListItemCharacteristicsCreateSerializer, ListItemSerializer, ListItemCreateSerializer, OrderItemSerializer, OrderItemCreateSerializer, OrderItemCharacteristicsSerializer, OrderItemCharacteristicsCreateSerializer

from rest_framework.decorators import action
from django.contrib.auth import authenticate, login
from rest_framework.response import Response
from django.contrib.auth import logout
from django.contrib.auth.models import User

from rest_framework import status

import random
from email.message import EmailMessage
import smtplib
from django.http import JsonResponse
from rest_framework import status

from rest_framework.permissions import IsAuthenticated, IsAdminUser

class VentsViewset(mixins.ListModelMixin, 
                   mixins.RetrieveModelMixin, 
                   GenericViewSet):
    queryset = Vent.objects.all()
    serializer_class = VentSerializer

    @action(url_path="with-characteristics", detail=False, methods=["GET"])
    def getVents(self, request, *args, **kwargs):

        vents = Vent.objects.all()

        ventCharacteristics = VentCharacteristics.objects.all()

        data = []
        
        try:

            for vent in vents:

                characteristics = ventCharacteristics.filter(vent=vent)

                item = {
                    'id': vent.id,
                    'title': vent.title,
                    'picture': vent.picture.url if vent.picture else '',
                    'characteristics': [{
                        'id': characteristic.characteristic.id,
                        'title': characteristic.characteristic.title
                    } for characteristic in characteristics],
                }

                data.append(item)

            return Response(data)

        except Exception as e:
            return Response({"error": str(e)})
                

class CharacteristicViewset(mixins.ListModelMixin, 
                   mixins.RetrieveModelMixin, 
                   GenericViewSet):
    queryset = Characteristic.objects.all()
    serializer_class = CharacteristicSerializer

class VentCharacteristicsViewset(mixins.ListModelMixin, 
                   mixins.RetrieveModelMixin, 
                   GenericViewSet):
    queryset = VentCharacteristics.objects.all()
    serializer_class = VentCharacteristicsSerializer

    def list(self, request, *args, **kwargs):
        
        vent = request.query_params.get('vent')

        if vent:
            
            queryset = self.queryset.filter(vent__id=vent)
        else:
            # Иначе показываем полный список
            queryset = self.queryset.all()


        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class ListsViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = List.objects.all()
    serializer_class = ListSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated):
            qs = super().get_queryset()
            
            # фильтруем по текущему юзеру
            qs = qs.filter(user=self.request.user)

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return ListCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):
    
        if self.action in ('update', 'create', 'delete'):
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    @action(url_path="fill-list", detail=False, methods=["POST"])
    def fillList(self, request, *args, **kwargs):
        
        user = request.user
        user_id = user.id

        vents = request.data

        if user.is_authenticated:
            try:
                list = List.objects.filter(user=user).first()

                for item in vents:
                    vent = Vent.objects.get(id=item['vent'])
                    quantity = item['quantity']

                    listItem = ListItem.objects.create(
                        list=list, 
                        vent=vent, 
                        quantity=quantity
                    )

                    characteristics = item['characteristics']

                    for characteristicItem in characteristics:

                        characteristic = Characteristic.objects.get(id=characteristicItem['characteristic'])

                        listItemCharacteristic = ListItemCharacteristics.objects.create(
                            listItem=listItem, 
                            characteristic=characteristic, 
                            value=characteristicItem['value']
                        )

                return Response({"success": True})
            except Exception as e:
                return Response({"error": str(e)})
        
        else:
            return Response({"error": "Пользователь не авторизован"})
        
    
    @action(url_path="with-items-and-characteristics", detail=False, methods=["GET"])
    def getItemsAndCharacteristics(self, request, *args, **kwargs):

        list = self.queryset[0]

        listItems = ListItem.objects.filter(list=list)

        data = []
        
        try:

            for item in listItems:

                itemCharacteristics = ListItemCharacteristics.objects.filter(listItem=item)

                dataItem = {
                    'id': item.id, 
                    'listItem': {
                        'vent': {
                            'id': item.vent.id, 
                            'title': item.vent.title, 
                            'picture': item.vent.picture.url if item.vent.picture else ''
                        }, 
                        'quantity': item.quantity
                    },
                    'characteristics': [{
                        'characteristic': {
                            'id': characteristic.characteristic.id, 
                            'title': characteristic.characteristic.title
                        },
                        'value': characteristic.value
                    } for characteristic in itemCharacteristics]
                }

                data.append(dataItem)

            return Response(data)

        except Exception as e:
            return Response({"error": str(e)})
        
    
class ListItemViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = ListItem.objects.all()
    serializer_class = ListItemSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated):
            qs = super().get_queryset()
            
            # фильтруем по текущему юзеру
            qs = qs.filter(list__user=self.request.user)

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return ListItemCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):

        permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
class ListItemCharacteristicsViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = ListItemCharacteristics.objects.all()
    serializer_class = ListItemCharacteristicsSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated):
            qs = super().get_queryset()
            
            # фильтруем по текущему юзеру
            qs = qs.filter(listItem__list__user=self.request.user)

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return ListItemCharacteristicsCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):

        permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

class StatusesViewset(mixins.ListModelMixin, 
                   mixins.RetrieveModelMixin,  
                   GenericViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer

class OrdersViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated):
            qs = super().get_queryset()
            
            if (not self.request.user.is_superuser):
                # фильтруем по текущему юзеру
                qs = qs.filter(user=self.request.user)

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return OrderCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):

        permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    @action(url_path="make-order", detail=False, methods=["POST"])
    def makeOrder(self, request, *args, **kwargs):
        
        user = request.user
        user_id = user.id

        data = request.data

        if user.is_authenticated:
            
            try:
                status = Status.objects.get(title="В обработке")
                doc = request.FILES.get('doc')
                task = request.FILES.get('task')
                payment_receipt = request.FILES.get('payment_receipt')

                comment = data.get('comment', '')

                order = Order.objects.create(
                    status=status,
                    user=user,
                    doc=doc, 
                    task=task, 
                    comment=comment, 
                    payment_receipt=payment_receipt
                )

                list_id = List.objects.filter(user=user_id).first().id

                list_items = ListItem.objects.filter(list__id=list_id)

                for item in list_items:

                    order_item = OrderItem.objects.create(
                        order=order, 
                        vent=item.vent, 
                        quantity=item.quantity
                    )

                    item_characteristics = ListItemCharacteristics.objects.filter(listItem__id=item.id)

                    for i_characteristic in item_characteristics:

                        order_item_characteristic = OrderItemCharacteristics.objects.create(
                            orderItem=order_item, 
                            characteristic=i_characteristic.characteristic, 
                            value=i_characteristic.value
                        )

                    item_characteristics.delete()

                list_items.delete()

                return Response({"success": True})
            except Exception as e:
                return Response({"error": str(e)})
        
        else:
            return Response({"error": "Пользователь не авторизован"})

    @action(url_path="for-master", detail=False, methods=["GET"])
    def getOrdersForMaster(self, request, *args, **kwargs):

        if (request.user.is_authenticated):

            role = request.user.profile.role.level

            if (role == 2):
                try:

                    queryset = self.queryset.filter(status__title__in=["Оплачен", "В производстве", "Выполнен"])

                    data = []

                    for order in queryset:

                        orderItems = OrderItem.objects.filter(order=order)

                        orderItemsData = []

                        for item in orderItems:

                            itemCharacteristics = OrderItemCharacteristics.objects.filter(orderItem=item)

                            dataOrderItem = {
                                'id': item.id, 
                                'vent': {
                                    'id': item.vent.id, 
                                    'title': item.vent.title, 
                                    'picture': item.vent.picture.url if item.vent.picture else ''
                                }, 
                                'quantity': item.quantity, 
                                'characteristics': [{
                                    'characteristic': {
                                        'id': characteristic.characteristic.id, 
                                        'title': characteristic.characteristic.title
                                    },
                                    'value': characteristic.value
                                } for characteristic in itemCharacteristics]
                            }

                            orderItemsData.append(dataOrderItem)

                        dataItem = {
                            'id': order.id, 
                            'status': {
                                'id': order.status.id, 
                                'title': order.status.title, 
                                'level': order.status.level
                            }, 
                            'user': order.user.id, 
                            'doc': order.doc.url if order.doc else '', 
                            'task': order.task.url if order.task else '', 
                            'comment': order.comment, 
                            'payment_receipt': order.payment_receipt.url if order.payment_receipt else '', 
                            'created_at': order.created_at, 
                            'orderItems': orderItemsData,
                        }

                        data.append(dataItem)

                    #serializer = self.get_serializer(queryset, many=True)

                    return Response(data)

                except Exception as e:
                    return Response({"error": str(e)})
                
            else:
                return Response({"error": "Вы не обладаете необходимыми правами"})
            
        else:
                return Response({"error": "Вы не обладаете необходимыми правами"})
        

    @action(url_path="with-items-and-characteristics", detail=False, methods=["GET"])
    def getOrdersWithItemsAndCharacteristics(self, request, *args, **kwargs):

        #orders = self.get_queryset()

        user = request.user

        all_orders = Order.objects.all()

        if (user.is_authenticated and user.profile.role.level == 1):
            orders = all_orders
        else: 
            orders = all_orders.filter(user=user)

        data = []
        
        try:

            for order in orders:

                orderItems = OrderItem.objects.filter(order=order)

                orderItemsData = []

                for item in orderItems:

                    itemCharacteristics = OrderItemCharacteristics.objects.filter(orderItem=item)

                    dataOrderItem = {
                        'id': item.id, 
                        'vent': {
                            'id': item.vent.id, 
                            'title': item.vent.title, 
                            'picture': item.vent.picture.url if item.vent.picture else ''
                        }, 
                        'quantity': item.quantity, 
                        'characteristics': [{
                            'characteristic': {
                                'id': characteristic.characteristic.id, 
                                'title': characteristic.characteristic.title
                            },
                            'value': characteristic.value
                        } for characteristic in itemCharacteristics]
                    }

                    orderItemsData.append(dataOrderItem)

                dataItem = {
                    'id': order.id, 
                    'status': {
                        'id': order.status.id, 
                        'title': order.status.title, 
                        'level': order.status.level
                    }, 
                    'user': order.user.id, 
                    'doc': order.doc.url if order.doc else '', 
                    'task': order.task.url if order.task else '', 
                    'comment': order.comment, 
                    'payment_receipt': order.payment_receipt.url if order.payment_receipt else '', 
                    'created_at': order.created_at, 
                    'orderItems': orderItemsData,
                }

                data.append(dataItem)

            return Response(data)

        except Exception as e:
            return Response({"error": str(e)})
    
class OrderItemViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated):
            qs = super().get_queryset()
            
            if (not self.request.user.is_superuser):
                # фильтруем по текущему юзеру
                qs = qs.filter(order__user=self.request.user)

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return OrderItemCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):
        
        permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
class OrderItemCharacteristicsViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = OrderItemCharacteristics.objects.all()
    serializer_class = OrderItemCharacteristicsSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated):
            qs = super().get_queryset()
            
            if (not self.request.user.is_superuser):
                # фильтруем по текущему юзеру
                qs = qs.filter(orderItem__order__user=self.request.user)

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return OrderItemCharacteristicsCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):
        
        permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

class RolesViewset(mixins.ListModelMixin, 
                   mixins.RetrieveModelMixin, 
                   GenericViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated and self.request.user.is_superuser):
            qs = super().get_queryset()

        return qs

class ProfilesViewset(mixins.ListModelMixin, 
                   mixins.CreateModelMixin, 
                   mixins.UpdateModelMixin, 
                   mixins.RetrieveModelMixin, 
                   mixins.DestroyModelMixin, 
                   GenericViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

    def get_queryset(self):

        qs = []

        if (self.request.user.is_authenticated and self.request.user.is_superuser):
            qs = super().get_queryset()

        return qs

    def get_serializer_class(self):
        if self.action in ('update', 'create'):
            return ProfileCreateSerializer
        return super().get_serializer_class()
    
    def get_permissions(self):
        
        permission_classes = [IsAdminUser, IsAuthenticated]
        return [permission() for permission in permission_classes]

class UserProfileViewset(GenericViewSet):
    @action(url_path="info", detail=False, methods=["GET"])
    def get_url(self, request, *args, **kwargs):
        user = request.user
        data = {
            "is_authenticated": user.is_authenticated
        }
        if user.is_authenticated:
            data.update({
                "id": user.id,
                "username": user.username, 
                "role": RoleSerializer(user.profile.role).data, 
                "name": user.first_name, 
                "phone_number": user.profile.phone_number, 
                "email": user.email, 
                "verification_code": user.profile.verification_code, 
                "is_verificated": user.profile.is_verificated
            })
        return Response(data)
    
    @action(url_path="login", detail=False, methods=["POST"])
    def login(self, request, *args, **kwargs):
        user = authenticate(username=self.request.data['username'], password=self.request.data['password'])
        success = False
        if user is not None:
            login(request, user)
            success  = True

        return Response({
            "success": success 
        })
    
    @action(url_path="logout", detail=False, methods=["POST"])
    def logout(self, request, *args, **kwargs):
        logout(request)
        return Response({"success": True})

    @action(url_path="register", detail=False, methods=["POST"])
    def register(self, request, *args, **kwargs):

        data = request.data

        # Простая валидация
        required_fields = ['username', 'email', 'password']
        if not all(field in data for field in required_fields):
            return Response(
                {"success": False, "error": "Missing required fields"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Проверка на существующего пользователя
            if User.objects.filter(username=data['username']).exists():
                return Response(
                    {"success": False, "error": "Username already exists"},
                    status=status.HTTP_400_BAD_REQUEST
                )
                
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password']
            )

            user.first_name=data['name']
            user.save()

            profile = user.profile  # Получаем профиль пользователя
            profile.phone_number = data['phoneNumber']
            profile.is_verificated = False
            verification_code = str(random.randint(100000, 999999))
            profile.verification_code = verification_code

            client_role = Role.objects.get(level=3)

            if client_role is not None: 
                profile.role = client_role

            profile.save()

            user_list = List.objects.create(user=user)

            try:
                # Создание письма
                msg = EmailMessage()
                msg['Subject'] = 'Подтверждение аккаунта'
                msg['From'] = 'test_vents@mail.ru'
                msg['To'] = data['email']
                
                # Формирование тела письма с кодом подтверждения
                message_body = f"""
                <!DOCTYPE html>
                <html lang="ru">
                <head>
                    <meta charset="UTF-8">
                    <title>Подтверждение аккаунта</title>
                </head>
                <body style="font-family:Arial,sans-serif;line-height:1.6;color:#333;background-color:#fafafa;padding:20px;">
                    <h2>Здравствуйте!</h2>
                    <p>Ваш аккаунт создан.</p>
                    <p>Для подтверждения электронной почты перейдите на сайт, нажав данную кнопку:</p>
                    <a href="http://localhost:5173/?code={verification_code}" target="_blank" style="display:inline-block;margin-top:10px;padding:10px 20px;border-radius:5px;background-color:#007bff;color:#fff;text-decoration:none;">Подтвердить аккаунт</a>
                </body>
                </html>
                """

                # Установите MIME-тип письма как HTML
                msg.set_content(message_body, subtype='html')

                # Настройки SMTP-сервера Mail.Ru
                smtp_server = 'smtp.mail.ru'
                smtp_port = 465
                smtp_user = 'test_vents@mail.ru'
                smtp_password = 'evPYznVLqRu63LrlDcmZ'

                # Отправка письма
                with smtplib.SMTP_SSL(smtp_server, smtp_port) as smtp:
                    smtp.set_debuglevel(1)  # Отладка
                    smtp.login(smtp_user, smtp_password)
                    smtp.send_message(msg)

                return Response({
                    "success": True,
                    "user_id": user.id
                }, status=status.HTTP_201_CREATED)

            except Exception as e:
                return Response({"error": f"Ошибка при отправке письма: {str(e)}"}), 500

            #return Response(
                #{"success": True, "user_id": user.id},
                #status=status.HTTP_201_CREATED
            #)
            
        except Exception as e:
            return Response(
                {"success": False, "error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
    @action(url_path="verify", detail=False, methods=["POST"])
    def verify(self, request, *args, **kwargs):
        
        user = request.user
        user_id = user.id

        data = request.data
        code = data['verification_code']

        user = User.objects.get(id=user_id)

        if code == user.profile.verification_code:
            user.profile.is_verificated = True
            user.save()
            return Response({"verificated": True})
        
        return Response({"verificated": False})