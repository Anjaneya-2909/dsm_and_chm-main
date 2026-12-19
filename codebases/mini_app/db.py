_STORE = {}


def save(key, value):
    _STORE[key] = value


def get(key):
    return _STORE.get(key)
