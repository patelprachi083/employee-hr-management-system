from django import forms

from .models import Employee


class EmployeeForm(forms.ModelForm):

    class Meta:

        model = Employee

        fields = "__all__"

    def clean_photo(self):

        photo = self.cleaned_data.get("photo")

        if not photo:

            return photo

        # Maximum 2 MB

        if photo.size > 2 * 1024 * 1024:

            raise forms.ValidationError(

                "Image size must be less than 2 MB."

            )

        allowed = [

            "image/jpeg",

            "image/png",

        ]

        if photo.content_type not in allowed:

            raise forms.ValidationError(

                "Only JPG, JPEG and PNG images are allowed."

            )

        return photo