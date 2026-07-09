from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import ChatRoom, Message


@login_required
def chat_room(request, user_id):

    other_user = get_object_or_404(User, id=user_id)

    room = ChatRoom.objects.filter(
        user1=request.user,
        user2=other_user
    ).first()

    if not room:
        room = ChatRoom.objects.filter(
            user1=other_user,
            user2=request.user
        ).first()

    if not room:
        room = ChatRoom.objects.create(
            user1=request.user,
            user2=other_user
        )

    if request.method == "POST":

        text = request.POST.get("message")

        if text.strip():

            Message.objects.create(
                room=room,
                sender=request.user,
                text=text
            )

        return redirect("chat_room", user_id=other_user.id)

    messages = Message.objects.filter(room=room).order_by("timestamp")

    return render(
        request,
        "chat/chat_room.html",
        {
            "room": room,
            "other_user": other_user,
            "messages": messages
        }
    )