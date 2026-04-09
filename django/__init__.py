# Minimal stub of the Django package to satisfy imports in tests when
# Django is not available in the execution environment. This is intentionally
# tiny and only provides django.test.TestCase as an alias to unittest.TestCase.
# It should not be used in production.

__all__ = ['test']
