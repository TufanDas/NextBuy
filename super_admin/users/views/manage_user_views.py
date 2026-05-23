from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View

# from accounts.models import Account

from ..manage_user_update_forms import UserUpdateForm
from ..services.manage_user_service import UserService


class ManageUserView(View):

    template_name = 'manage_user/manage_user.html'

    def get(self, request):

        users = UserService.get_all_users()

        form = UserUpdateForm()

        context = {
            'users': users,
            'form': form
        }

        return render(request, self.template_name, context)

    def post(self, request):

        user_id = request.POST.get('user_id')

        user = UserService.get_user_by_id(user_id)

        form = UserUpdateForm(
            request.POST,
            instance=user
        )

        if form.is_valid():

            updated_user = UserService.update_user(form)

            row_html = render_to_string(
                'manage_user/user_row.html',
                {'user': updated_user}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'User updated successfully',
                'row_html': row_html,
                'user_id': updated_user.id

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })


class DeleteUserView(View):

    def post(self, request, user_id):

        user = UserService.get_user_by_id(user_id)

        UserService.delete_user(user)

        return JsonResponse({

            'status': 'success',
            'message': 'User deleted successfully'

        })