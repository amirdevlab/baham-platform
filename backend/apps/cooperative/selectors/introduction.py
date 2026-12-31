from apps.cooperative.models import CooperativeIntroduction


def get_public_introduction() -> CooperativeIntroduction | None:
    return CooperativeIntroduction.objects.order_by("created_at").first()
