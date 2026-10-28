# backend/celery_app.py

from celery import Celery

def make_celery(app):
    # why are we passing app? because it needs app context to query db which we can do inside flask app context,
    # without app context
    #"RuntimeError: No application found" when Celery tries to run a task without context.

    celery = Celery(
        app.import_name,           # name of the app:- used internally by Celery
        broker='redis://localhost:6379/0',   # broker is used as message queue, don't overthinkg about /0 that is just namespace
        backend='redis://localhost:6379/0',  # backend stores task results
    )

    # This subclass overrides __call__ so every task runs inside
    # Flask's application context automatically
    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery