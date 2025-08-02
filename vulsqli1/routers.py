class DatabaseRouter:
    """
    A router to control all database operations on models for different
    applications.
    """
    def db_for_read(self, model, **hints):
        """
        Suggest the database that should be used for reads of objects of type
        `model`.
        """
        if model._meta.app_label == 'appsqli1':
            return 'appsqli1'
        elif model._meta.app_label == 'appsqli2':
            return 'appsqli2'
        elif model._meta.app_label == 'appsqli3':
            return 'appsqli3'
        return 'default'

    def db_for_write(self, model, **hints):
        """
        Suggest the database that should be used for writes of objects of type
        `model`.
        """
        if model._meta.app_label == 'appsqli1':
            return 'appsqli1'
        elif model._meta.app_label == 'appsqli2':
            return 'appsqli2'
        elif model._meta.app_label == 'appsqli3':
            return 'appsqli3'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow any relation if a model in the appsqli1, appsqli2, or appsqli3 apps is
        involved.
        """
        if obj1._meta.app_label in ['appsqli1', 'appsqli2', 'appsqli3'] or obj2._meta.app_label in ['appsqli1', 'appsqli2', 'appsqli3']:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the appsqli1, appsqli2, and appsqli3 apps' models get created on the
        right database.
        """
        if app_label == 'appsqli1':
            return db == 'appsqli1'
        elif app_label == 'appsqli2':
            return db == 'appsqli2'
        elif app_label == 'appsqli3':
            return db == 'appsqli3'
        return None