from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, StatusViewSet, PriorityViewSet, task_list

router = DefaultRouter()
router.register(r'tasks', TaskViewSet)
router.register(r'priorities', PriorityViewSet)
router.register(r'statuses', StatusViewSet)

urlpatterns = [
    path('', task_list, name='task_list'),
    path('api/', include(router.urls)),
    path('api/priorities/', PriorityViewSet.as_view({'get': 'list', 'post': 'create'}), name='priority-list'),
    path('api/statuses/', StatusViewSet.as_view({'get': 'list', 'post': 'create'}), name='status-list'),
]