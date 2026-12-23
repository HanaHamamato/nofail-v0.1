from .defer import auto_defer, reply
from .errors import handle_errors

__all__ = ["protect", "reply"]


def protect(bot, wait=2.0, message="something broke, try again"):
    tree = getattr(bot, "tree", bot)
    auto_defer(tree, wait)
    handle_errors(tree, message)
