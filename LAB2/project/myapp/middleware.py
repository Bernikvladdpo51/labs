import os
import datetime


class RequestLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        log_path = os.environ.get('LOG_FILE_PATH', '/var/log/django/requests.log')
        os.makedirs(os.path.dirname(log_path), exist_ok=True)
        with open(log_path, 'a', encoding='utf-8') as f:
            now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            ip = request.META.get('REMOTE_ADDR', 'unknown')
            f.write(f'{now} {ip} {request.method} {request.path}\n')
        return self.get_response(request)
