from accounts.models import Account


class UserService:

    @staticmethod
    def get_all_users():

        return Account.objects.all().order_by('-id')

    @staticmethod
    def get_user_by_id(user_id):

        return Account.objects.get(id=user_id)

    @staticmethod
    def update_user(form):

        return form.save()

    @staticmethod
    def delete_user(user):
        is_delete = user.delete()
        if is_delete:
            print("user delete success full")
        else:
            print("user delete success full")