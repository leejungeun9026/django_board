from django.urls import path
from .import views

# @RequestMapping("/posts") 같은 컨트롤러(앱) 단위 네임스페이스
app_name = 'posts'

urlpatterns = [
    path("create/", views.create_post, name='create'),

    # <int:post_id> = 경로 변수, URL 경로에서 변수 받는 방식
    path("<int:post_id>/", views.get_post, name='read'),
    path("<int:post_id>/update/", views.update_post, name='update'),
    path("<int:post_id>/delete/", views.delete_post, name='delete'),
    path("", views.get_posts, name='list'),
]

