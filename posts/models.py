from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    password = models.CharField(max_length=100)
    username = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # 모델의 데이터 구조 외적인 설정을 담당
    # DB, Admin, 정렬 방식 제어, 없어도 동작
    # 실무에서는 거의 항상 사용
    class Meta:
        # MySQL에 생성될 실제 테이블 이름을 지정(설정하지 않으면 앱이름_posts)
        db_table = 'posts'
        # Admin 페이지에서 모델의 단수 이름 지정
        verbose_name = '게시글'
        # Admin 페이지에서 모델의 복수 이름 지정
        verbose_name_plural = '게시글 목록'

    def __str__(self):
        return self.title