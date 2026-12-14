from django.conf import settings
from django.db import models

class TodoList(models.Model):
    # owner = whose drawer this is
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='lists',
    )
    name = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def open_count(self):
        return self.items.filter(is_done=False).count()

    def __str__(self):
        return self.name


class Item(models.Model):
    todo_list = models.ForeignKey(
        TodoList,
        on_delete=models.CASCADE,
        related_name='items',
    )
    text = models.CharField(max_length=200)
    is_done = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['is_done', 'created']

    def __str__(self):
        return self.text
    