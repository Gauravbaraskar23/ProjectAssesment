  
from django.contrib import admin
from .models import Project, Client, Contact, Subscriber
from PIL import Image
from django.core.files import File
from django.core.files.temp import NamedTemporaryFile
import os


def crop_image(image_field, width=450, height=350):
    ext = os.path.splitext(image_field.name)[1].lower()

    # ❌ SVG cannot be processed by PIL
    if ext == ".svg":
        return None

    img = Image.open(image_field)

    # Fix RGBA → RGB for JPG saving
    if img.mode == "RGBA":
        img = img.convert("RGB")

    img = img.resize((width, height), Image.Resampling.LANCZOS)

    temp = NamedTemporaryFile(suffix=".jpg")
    img.save(temp, format='JPEG', quality=90)
    temp.seek(0)

    return temp


# ---------------------------
#   PROJECT ADMIN
# ---------------------------

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

    def save_model(self, request, obj, form, change):
        if obj.image:
            ext = os.path.splitext(obj.image.name)[1].lower()

            # If SVG → save directly
            if ext == ".svg":
                super().save_model(request, obj, form, change)
                return

            # JPG/PNG → crop
            temp = crop_image(obj.image, 450, 350)
            if temp:
                obj.image.save(os.path.basename(obj.image.name), File(temp), save=False)

        super().save_model(request, obj, form, change)


# ---------------------------
#   CLIENT ADMIN
# ---------------------------

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation')

    def save_model(self, request, obj, form, change):
        if obj.image:
            ext = os.path.splitext(obj.image.name)[1].lower()

            if ext == ".svg":
                super().save_model(request, obj, form, change)
                return

            temp = crop_image(obj.image, 300, 300)
            if temp:
                obj.image.save(os.path.basename(obj.image.name), File(temp), save=False)

        super().save_model(request, obj, form, change)


# ---------------------------
#   CONTACT ADMIN
# ---------------------------

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'mobile', 'city', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'subscribed_at')
    search_fields = ('email',)
