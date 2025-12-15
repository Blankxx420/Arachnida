from requests import get


class Spider:

    def __init__(self, args, max_depth):
        self.args = args
        self.max_depth = max_depth
        self.path = args.p
        self.__request_from_url()
    
    def __request_from_url(self):
        if self.max_depth == 1 :
            r = get(self.args.URL)
            if r.status_code != 200:
                raise Exception(f"Failed to fetch {self.args.URL}. Status code: {r.status_code}")
            