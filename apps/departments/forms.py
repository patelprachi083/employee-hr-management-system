from django import forms

from .models import Department


class DepartmentForm(forms.ModelForm):

    class Meta:

        model = Department

        fields = [

            "name",

            "code",

            "description",

            "is_active"

        ]

        widgets = {

            "description": forms.Textarea(

                attrs={

                    "rows": 3

                }

            )

        }

    def clean_name(self):

        name = self.cleaned_data["name"]

        return name.strip()

    def clean_code(self):

        code = self.cleaned_data["code"]

        return code.upper().strip()