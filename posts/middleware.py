import logging
from datetime import datetime

loggers = logging.getLogger('mylogger')

class MyLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        ip = request.META.get('REMOTE_ADDR')
        user = request.user
        method = request.method
        path  = request.get_full_path()

        log = f'{timestamp} {ip} {user} {method} {path}'

        loggers.info(log)

        return self.get_response(request)

