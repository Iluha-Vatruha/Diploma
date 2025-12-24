"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from rest_framework.routers import DefaultRouter
from vents.api import VentsViewset, ListsViewset, StatusesViewset, OrdersViewset, RolesViewset, ProfilesViewset, UserProfileViewset, CharacteristicViewset, VentCharacteristicsViewset, ListItemViewset, ListItemCharacteristicsViewset, OrderItemViewset, OrderItemCharacteristicsViewset

from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register("vents", VentsViewset, basename="vents")
router.register("characteristics", CharacteristicViewset, basename="characteristics")
router.register("vent-characteristics", VentCharacteristicsViewset, basename="vent-characteristics")
router.register("list-items", ListItemViewset, basename="list-items")
router.register("list-item-characteristics", ListItemCharacteristicsViewset, basename="list-item-characteristics")
router.register("lists", ListsViewset, basename="lists")
router.register("statuses", StatusesViewset, basename="statuses")
router.register("orders", OrdersViewset, basename="orders")
router.register("order-items", OrderItemViewset, basename="order-items")
router.register("order-item-characteristics", OrderItemCharacteristicsViewset, basename="order-item-characteristics")
router.register("roles", RolesViewset, basename="roles")
router.register("profiles", ProfilesViewset, basename="profiles")
router.register("user", UserProfileViewset, basename="user")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
