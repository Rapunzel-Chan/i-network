from django.urls import include, path, re_path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from e_network.apps import ENetworkConfig
from e_network.views import NetworkElementViewSet, ProductViewSet, RegisterView

app_name = ENetworkConfig.name

router = DefaultRouter()
router.register(r"products", ProductViewSet)
router.register(r"network", NetworkElementViewSet)

schema_view = get_schema_view(
    openapi.Info(
        title="Electronics Network API",
        default_version="v1",
        description="API для торговой сети электроники",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@electronics.local"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("api/", include(router.urls)),
    path("api/register/", RegisterView.as_view(), name="register"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    re_path(r"^swagger(?P<format>\.json|\.yaml)$", schema_view.without_ui(cache_timeout=0), name="schema-json"),
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]
