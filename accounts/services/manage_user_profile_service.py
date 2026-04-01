from accounts.models import UserProfile

def get_user_profile(user):
    return UserProfile.objects.get(user_id=user.id)