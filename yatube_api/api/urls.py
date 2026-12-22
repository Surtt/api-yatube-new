from django.urls import include, path
from rest_framework import routers
from rest_framework.authtoken import views

from .views import CommentViewSet, GroupViewSet, PostViewSet

router_v1 = routers.DefaultRouter()
router_v1.register(r'posts', PostViewSet, basename='posts')
router_v1.register(r'groups', GroupViewSet, basename='groups')
router_v1.register(
    r'posts/(?P<post_id>\d+)/comments', CommentViewSet, basename='comments'
)

urlpatterns_v1 = [
    path('', include(router_v1.urls)),
    path('api-token-auth/', views.obtain_auth_token, name='api_token_auth'),
]

urlpatterns = [
    path('v1/', include(urlpatterns_v1)),
]
