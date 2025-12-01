class MobileOrFullMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        user_agent = request.META.get('HTTP_USER_AGENT', '').lower()
        is_mobile = any(device in user_agent for device in ['mobile', 'android', 'iphone'])

        if is_mobile:
            prefix = "mobile/"
        else:
            prefix = "full/"

        if hasattr(response, 'template_name') and response.template_name:
            if isinstance(response.template_name, str):
                response.template_name = prefix + response.template_name
            elif isinstance(response.template_name, list):
                response.template_name = [prefix + name for name in response.template_name]

        return response