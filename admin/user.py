from sqladmin import ModelView
from app.models.user import User

class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.email, User.name]
    column_searchable_list = [User.email]
    column_sortable_list = [User.id]
