"""Set DUT_BLENDER_THREADS to a positive integer to cap one render process."""
import os


def render_threads(default=6):
    value = os.getenv('DUT_BLENDER_THREADS')
    if value is None:
        return default
    try:
        limit = int(value)
    except ValueError:
        raise ValueError('DUT_BLENDER_THREADS must be a positive integer') from None
    if limit < 1:
        raise ValueError('DUT_BLENDER_THREADS must be a positive integer')
    return min(default, limit)
