from django.conf import settings
import requests

def make_api_request(method, endpoint, payload=None, params=None):
    resp = requests.request(
        method,
        'https://%sapi/%s' % (settings.FORUM_URL, endpoint),
        params=params,
        data=payload,
        headers={
            'XF-Api-Key': settings.FORUM_API_KEY,
            'XF-Api-User': '1'
        }
    )

    return resp.json()

def add_user_to_group(user_id, group_id):
    try:
        user_data = make_api_request('GET', 'users/%s' % user_id)

        groups = user_data['user']['secondary_group_ids']
        if group_id not in groups:
            groups.append(group_id)
            # Must use tuples for PHP array format
            payload = [('secondary_group_ids[]', str(group_id)) for group_id in groups]
            resp = make_api_request('POST', 'users/%s' % user_id, payload)
            return resp.get('success')
    except Exception as e:
        return False
    return True


def get_user_info(user_id):
    try:
        user_data = make_api_request('GET', 'users/%s' % user_id)
    except Exception as e:
        return (None, None)
    else:
        return (user_data['user']['username'], user_data['user']['custom_fields'].get('verificationcode', ''))


class PaginatedAPIList:
    def __init__(self, endpoint, items_name, base_params=None):
        self.endpoint = endpoint
        self.items_name = items_name
        self.base_params = base_params or {}

    def __iter__(self):
        return PaginatedAPIIterator(self.endpoint, self.items_name, self.base_params)


def get_user_threads(user_id):
    return PaginatedAPIList('threads', 'threads', {'starter_id': user_id})


def get_user_threads_in_forum(user_id, forum_id):
    return PaginatedAPIList('forums/%s/threads' % forum_id, 'threads', {'starter_id': user_id})


class PaginatedAPIIterator(object):
    page = None
    page_posts = None
    index = None

    def __init__(self, endpoint, items_name, base_params=None):
        self.endpoint = endpoint
        self.items_name = items_name
        self.page = 0
        self.response = {items_name: [], 'pagination': {'last_page': 1}}
        self.index = 0
        self.base_params = base_params or {}

    def __next__(self):
        if self.index >= len(self.response[self.items_name]):
            print(self.index, self.response)
            if self.page >= self.response['pagination']['last_page']:
                raise StopIteration

            self.page += 1
            try:
                self.response = make_api_request('GET', self.endpoint, params=dict(**self.base_params, page=self.page))
            except Exception as e:
                print(e)
                raise e  # raise StopIteration
            if not self.response.get(self.items_name):
                raise StopIteration
            self.index = 0
        post = self.response[self.items_name][self.index]
        self.index += 1
        return post


class ThreadAPIIterator(PaginatedAPIIterator):
    def __init__(self, thread_id):
        return super().__init__(self, 'threads/%s/posts' % thread_id, 'posts')


class ThreadPosts:
    def __init__(self, thread_id):
        self.thread_id = thread_id

    def __iter__(self):
        return ThreadAPIIterator(self.thread_id)


def get_thread_posts(thread_id):
    return ThreadPosts(thread_id)
