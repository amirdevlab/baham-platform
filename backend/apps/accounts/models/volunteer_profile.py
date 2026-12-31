from django.db import models

from common.models import TimeStampedUUIDModel
from .user import User


class VolunteerProfile(TimeStampedUUIDModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="volunteer_profile")
    profile_data = models.JSONField(default=dict)

    class Meta:
        db_table = "accounts_volunteer_profiles"

    def __str__(self) -> str:
        return f"VolunteerProfile({self.user_id})"
