import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message


# CREATE
@csrf_exempt
def create_message(request):
    if request.method == "POST":
        data = json.loads(request.body)

        message = Message.objects.create(
            name=data.get("name"),
            email=data.get("email"),
            content=data.get("content")
        )

        return JsonResponse({
            "status": "success",
            "id": message.id
        })

    return JsonResponse({"error": "Invalid request"}, status=400)


# READ ALL
def get_messages(request):
    if request.method == "GET":
        messages = list(Message.objects.values())
        return JsonResponse(messages, safe=False)


# READ ONE
def get_message(request, pk):
    try:
        message = Message.objects.get(id=pk)
        return JsonResponse({
            "id": message.id,
            "name": message.name,
            "email": message.email,
            "content": message.content
        })
    except Message.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)


# UPDATE
@csrf_exempt
def update_message(request, pk):
    if request.method == "PUT":
        try:
            message = Message.objects.get(id=pk)
            data = json.loads(request.body)

            message.name = data.get("name", message.name)
            message.email = data.get("email", message.email)
            message.content = data.get("content", message.content)
            message.save()

            return JsonResponse({"status": "updated"})
        except Message.DoesNotExist:
            return JsonResponse({"error": "Not found"}, status=404)

    return JsonResponse({"error": "Invalid request"}, status=400)


# DELETE
@csrf_exempt
def delete_message(request, pk):
    if request.method == "DELETE":
        try:
            message = Message.objects.get(id=pk)
            message.delete()
            return JsonResponse({"status": "deleted"})
        except Message.DoesNotExist:
            return JsonResponse({"error": "Not found"}, status=404)

    return JsonResponse({"error": "Invalid request"}, status=400)