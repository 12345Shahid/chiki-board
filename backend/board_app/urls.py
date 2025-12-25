from django.urls import path
from .views import ChikiMaathList, ChikiBoardDetail, ChikiKajAdd

urlpatterns = [
    path('list/', ChikiMaathList.as_view(), name='board_list'),
    path('detail/<int:pk>/', ChikiBoardDetail.as_view(), name='board_detail'),
    path('kaj/add/', ChikiKajAdd.as_view(), name='task_add'),
]
