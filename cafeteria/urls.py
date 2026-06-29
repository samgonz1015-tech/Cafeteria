from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r"usuarios", UsuarioViewSet)
router.register(r"cafeteria", CafeteriaViewSet)
router.register(r"categoria", CategoriaViewSet)
router.register(r"roles", RolesViewSet)
router.register(r"producto", ProductoViewSet)
router.register(r"pedido", PedidoViewSet)
router.register(r"pago", PagoViewSet)
router.register(r"detalles", DetallePedidoViewSet)

urlpatterns= [path("api/", include(router.urls)),]