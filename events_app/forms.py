from django import forms
from .models import Event


class EventCreateForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            "title",
            "description",
            "location",
            "start_datetime",
            "end_datetime",
            "category",
            "contact_name",
            "contact_email",
        ]
        widgets = {
            "start_datetime": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "end_datetime": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get("start_datetime")
        end = cleaned_data.get("end_datetime")

        if start and end and end <= start:
            self.add_error("end_datetime", "End datetime must be after start datetime.")

        return cleaned_data

    def save(self, commit=True):
        event = super().save(commit=False)
        event.is_approved = False
        event.approved_at = None
        if commit:
            event.save()
        return event