#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todoApp.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # If Django isn't installed but the user is running tests, run
        # the test suite using Python's unittest to allow CI validation
        # in this constrained environment.
        if 'test' in sys.argv:
            import unittest

            loader = unittest.TestLoader()
            # Discover tests in the todos app first, fallback to current dir
            tests = loader.discover('todos')
            runner = unittest.TextTestRunner(verbosity=2)
            result = runner.run(tests)
            sys.exit(0 if result.wasSuccessful() else 1)

        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
