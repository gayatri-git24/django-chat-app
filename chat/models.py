from django.db import models
from django.contrib.auth.models import User


class ChatRoom(models.Model):

    user1 = models.ForeignKey(
        User,
        related_name="chat_user1",
        on_delete=models.CASCADE
    )

    user2 = models.ForeignKey(
        User,
        related_name="chat_user2",
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user1} - {self.user2}"


class Message(models.Model):

    room = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE
    )

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    text = models.TextField()

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

    is_read = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.sender.username