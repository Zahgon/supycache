#!/usr/bin/env python
# -*- coding: utf-8 -*-
from functools import wraps


class CacheDecoratorFactory:

    def __init__(self, backend, cache_key='', expire_key='', **other_kwargs):
        self._backend = backend
        self._backend.config.update(other_kwargs)

        if cache_key:
            self.key = cache_key
            self._wrapped = self._caching_wrapper

        if expire_key:
            self.key = expire_key
            self._wrapped = self._expiry_wrapper

        self.ignore_errors = other_kwargs.get('ignore_errors', True)

    def __call__(self, func):
        return self._wrapped(func)

    def _expiry_wrapper(self, func):
        @wraps(func)
        pass

    def _caching_wrapper(self, func):
        @wraps(func)
        pass
