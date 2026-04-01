from accounts.models import Account

def create_account(first_name,last_name,email,username,password):
    user = Account.objects.create_user(first_name=first_name, last_name=last_name, email=email, username=username,  password=password)
    return user

def account_exists_or_not(email):
    return Account.objects.filter(email=email).exists()

def get_user_by_email(email):
    user = Account.objects.get(email__exact=email) # case sensitive exact 
    return user

def get_user_by_id(uid):
    user = Account.objects.get(pk=uid)
    return user

def get_user_by_username(username):
    user = Account.objects.get(username__exact=username) # case sensitive
    return user
