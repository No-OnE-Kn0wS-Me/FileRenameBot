# Keeps track of users who already have a rename running, so one user
# cannot start dozens of downloads at once (issue #70).

_BUSY = set()


def is_busy(user_id):
    return user_id in _BUSY


def set_busy(user_id):
    _BUSY.add(user_id)


def clear_busy(user_id):
    _BUSY.discard(user_id)
